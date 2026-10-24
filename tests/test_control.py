import hashlib
import json
import os
import signal
import subprocess
import sys
import threading
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from transpile_study.control import commands
from transpile_study.control.commands import foreground_argv, parse_runs, resume, start, status, stop
from transpile_study.control.components import pipeline
from transpile_study.control.components.pipeline import config_sha256, pipeline_steps, run_pipeline
from transpile_study.control.components.process import (
    is_alive, is_start_process, kill_containers, launch_detached, signal_stop,
)
from transpile_study.control.components.progress import RunProgress, progress, render_status
from transpile_study.control.components.state import read_state, update_state
from transpile_study.shared.control import StopFlag, run_lock

REPO = Path(__file__).resolve().parents[1]
CONFIG = str(REPO / "configs" / "experiment.yaml")
T0 = datetime(2026, 10, 23, 9, 0, tzinfo=timezone.utc)


def at(minutes: float) -> datetime:
    return T0 + timedelta(minutes=minutes)


@pytest.fixture(autouse=True)
def tmp_runs(tmp_path, monkeypatch):
    """Every test works in its own directory, so runs/ and results/ are temporary."""
    monkeypatch.chdir(tmp_path)
    return tmp_path / "runs"


@pytest.fixture
def keep_signal_handlers():
    """The foreground path installs a StopFlag; put pytest's handlers back afterwards."""
    old = signal.getsignal(signal.SIGTERM), signal.getsignal(signal.SIGINT)
    yield
    signal.signal(signal.SIGTERM, old[0])
    signal.signal(signal.SIGINT, old[1])


def wait_gone(pid: int, timeout: float = 10) -> None:
    deadline = time.monotonic() + timeout
    while is_alive(pid):
        assert time.monotonic() < deadline, f"pid {pid} still alive"
        time.sleep(0.02)


def fake_start_process(run_id: str, code: str = "import time; time.sleep(30)") -> subprocess.Popen:
    """A child whose command line reads like `study start --run-id <run_id>`, leading its own process group."""
    return subprocess.Popen([sys.executable, "-c", code, "transpile_study.cli", "start", "--run-id", run_id],
                            stdout=subprocess.PIPE, start_new_session=True)


def recorded_start(run_id: str, pid: int | None, status: str = "running", **fields) -> dict:
    return update_state(run_id, argv=foreground_argv(CONFIG, run_id, [1], None, None), pid=pid, status=status,
                        **fields)


# ---- pipeline -------------------------------------------------------------------------------

def test_pipeline_steps_order():
    assert pipeline_steps([1, 2]) == ["run-1", "evaluate-1", "run-2", "evaluate-2", "analyze"]


def test_pipeline_stops_between_steps():
    stop, called = StopFlag(), []
    def fake(name):
        def f(*a, **k): called.append(name); stop.set() if name == "run-1" else None; return "finished"
        return f
    result = run_pipeline("configs/experiment.yaml", "debug-x", [1, 2], None, None, stop,
                          stages={s: fake(s) for s in ("run-1", "evaluate-1", "run-2", "evaluate-2", "analyze")})
    assert result == "stopped" and called == ["run-1"]


def test_pipeline_records_each_step_and_stops_when_a_stage_stops():
    steps = []
    def fake(name):
        def f():
            steps.append((name, read_state("debug-x")["step"]))
            return "stopped" if name == "evaluate-2" else "finished"
        return f
    result = run_pipeline(CONFIG, "debug-x", [1, 2], None, None, StopFlag(),
                          stages={s: fake(s) for s in pipeline_steps([1, 2])})
    assert result == "stopped"
    assert steps == [(s, s) for s in ("run-1", "evaluate-1", "run-2", "evaluate-2")]


def test_production_stages_run_evaluate_and_analyze_the_run_directories(monkeypatch):
    from transpile_study.analysis import report
    from transpile_study.evaluate import stage
    from transpile_study.run import orchestrate
    calls = []
    monkeypatch.setattr(orchestrate, "run_main", lambda *a: calls.append(("run", *a)) or "finished")
    monkeypatch.setattr(stage, "evaluate_run", lambda *a: calls.append(("evaluate", *a)) or "finished")
    monkeypatch.setattr(report, "write_analysis", lambda *a: calls.append(("analyze", *a)))
    stop = StopFlag()
    assert run_pipeline(CONFIG, "debug-x", [1, 2], "sample.json", 3, stop) == "finished"
    run1, run2 = Path("runs/debug-x/run-1"), Path("runs/debug-x/run-2")
    assert calls == [
        ("run", CONFIG, "debug-x", 1, "sample.json", 3, False, stop),
        ("evaluate", CONFIG, run1, False, stop),
        ("run", CONFIG, "debug-x", 2, "sample.json", 3, False, stop),
        ("evaluate", CONFIG, run2, False, stop),
        ("analyze", CONFIG, [run1, run2], Path("results/debug-x")),
    ]


MAIN_FILES = {"src/a.py": "v1\n", "configs/experiment.yaml": "seed: 1\n", "report/notes.md": "v1\n"}


def main_run_recorded(commit) -> None:
    """A main run whose control.json records the repo's first commit and its config's sha."""
    first = commit(MAIN_FILES)
    update_state("main", argv=foreground_argv("configs/experiment.yaml", "main", [1], None, None), pid=None,
                 status="starting", config_sha256=config_sha256("configs/experiment.yaml"), git_commit=first)


def steps_that(after_run_1) -> tuple[list[str], dict]:
    """Fake stages recording their calls; run-1 also calls after_run_1()."""
    called = []
    def fake(name):
        def f():
            called.append(name)
            if name == "run-1":
                after_run_1()
            return "finished"
        return f
    return called, {s: fake(s) for s in pipeline_steps([1])}


def test_a_commit_under_src_fails_the_main_run_before_its_next_step(commit, monkeypatch, keep_signal_handlers):
    main_run_recorded(commit)
    called, stages = steps_that(lambda: commit({"src/a.py": "v2\n"}))
    monkeypatch.setattr(commands, "run_pipeline", lambda *a: pipeline.run_pipeline(*a, stages=stages))
    with pytest.raises(SystemExit):
        start("configs/experiment.yaml", "main", [1], None, None, foreground=True)
    assert called == ["run-1"]
    state = read_state("main")
    assert (state["status"], state["step"]) == ("failed", "run-1")
    assert state["error"] == ("SystemExit: refusing to run evaluate-1 of run 'main': committed since `study start`: "
                              "src/a.py")


def test_a_config_edit_stops_the_main_run_before_its_next_step(commit):
    main_run_recorded(commit)
    called, stages = steps_that(lambda: Path("configs/experiment.yaml").write_text("seed: 2\n"))
    with pytest.raises(SystemExit, match=r"evaluate-1 of run 'main': configs/experiment\.yaml changed since"):
        run_pipeline("configs/experiment.yaml", "main", [1], None, None, StopFlag(), stages=stages)
    assert called == ["run-1"]


def test_an_uncommitted_edit_under_src_stops_the_main_run_naming_it(commit):
    main_run_recorded(commit)
    called, stages = steps_that(lambda: Path("src/b.py").write_text("x = 1\n"))
    with pytest.raises(SystemExit, match=r"evaluate-1 of run 'main': uncommitted changes: src/b\.py"):
        run_pipeline("configs/experiment.yaml", "main", [1], None, None, StopFlag(), stages=stages)
    assert called == ["run-1"]


def test_write_up_commits_do_not_stop_a_main_run(commit):
    main_run_recorded(commit)
    called, stages = steps_that(lambda: commit({"report/notes.md": "v2\n", "proposal/proposal.tex": "v1\n"}))
    assert run_pipeline("configs/experiment.yaml", "main", [1], None, None, StopFlag(), stages=stages) == "finished"
    assert called == ["run-1", "evaluate-1", "analyze"]


# ---- state ----------------------------------------------------------------------------------

def test_update_state_merges_fields_and_replaces_the_file_atomically(tmp_runs):
    assert read_state("debug-x") is None
    update_state("debug-x", status="starting", pid=None)
    state = update_state("debug-x", pid=7)
    assert state == read_state("debug-x")
    assert (state["status"], state["pid"]) == ("starting", 7)
    assert datetime.fromisoformat(state["updated_at"]).tzinfo is not None
    assert [p.name for p in (tmp_runs / "debug-x").iterdir()] == ["control.json"]


def test_concurrent_updates_keep_every_field():
    threads = [threading.Thread(target=update_state, args=("debug-x",), kwargs={f"f{i}": i}) for i in range(20)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    state = read_state("debug-x")
    assert all(state[f"f{i}"] == i for i in range(20))


# ---- process --------------------------------------------------------------------------------

def test_launch_detached_starts_a_new_session_and_appends_to_the_log(tmp_runs):
    log = tmp_runs / "debug-x" / "console.log"
    log.parent.mkdir(parents=True)
    log.write_text("earlier\n")
    code = "import os, sys; print(os.getsid(0) == os.getpid(), repr(sys.stdin.read()), flush=True); print('err', file=sys.stderr)"
    pid = launch_detached([sys.executable, "-c", code], log)
    wait_gone(pid)
    assert log.read_text() == "earlier\nTrue ''\nerr\n"


def test_kill_containers_kills_every_container_labeled_with_the_run(tmp_path):
    fake = tmp_path / "engine"
    fake.write_text('#!/bin/sh\necho "$@" >> "$(dirname "$0")/calls"\n'
                    'if [ "$1" = ps ]; then case "$4" in *debug-x) printf "c1\\nc2\\n";; esac; fi\n')
    fake.chmod(0o755)
    assert kill_containers(str(fake), "debug-x") == 2
    assert kill_containers(str(fake), "debug-y") == 0
    assert (tmp_path / "calls").read_text().splitlines() == [
        "ps -q --filter label=transpile-study.run=debug-x", "kill c1 c2",
        "ps -q --filter label=transpile-study.run=debug-y",
    ]


def test_kill_containers_reports_an_unreachable_engine(tmp_path):
    fake = tmp_path / "engine"
    fake.write_text("#!/bin/sh\necho 'permission denied' >&2\nexit 1\n")
    fake.chmod(0o755)
    with pytest.raises(SystemExit, match="permission denied"):
        kill_containers(str(fake), "debug-x")


# ---- start ----------------------------------------------------------------------------------

def test_start_refuses_while_running(tmp_runs, monkeypatch):
    recorded_start("debug-x", os.getpid())
    monkeypatch.setattr(commands, "launch_detached", lambda *a: pytest.fail("launched a second process"))
    with pytest.raises(SystemExit, match="already running"):
        start(CONFIG, "debug-x", [1], None, None, foreground=False)


def test_start_refuses_a_dirty_tree_for_main_runs(commit, monkeypatch):
    commit({"src/a.py": "x = 1\n"})
    Path("src/a.py").write_text("x = 2\n")
    monkeypatch.setattr(commands, "launch_detached", lambda *a: pytest.fail("launched from a dirty tree"))
    with pytest.raises(SystemExit, match="uncommitted"):
        start(CONFIG, "main", [1], None, None, foreground=False)
    assert read_state("main") is None


def test_start_records_provenance_and_launches_the_foreground_pipeline(monkeypatch, capsys):
    launched = []
    monkeypatch.setattr(commands, "launch_detached", lambda argv, log: launched.append((argv, log)) or 4242)
    monkeypatch.setattr(commands, "head_commit", lambda: "abc123")
    start(CONFIG, "debug-x", None, "sample.json", 3, foreground=False)
    argv = [sys.executable, "-m", "transpile_study.cli", "start", "--config", CONFIG, "--run-id", "debug-x",
            "--runs", "1,2,3", "--sample", "sample.json", "--limit", "3", "--foreground"]   # runs: 3 in the config
    assert launched == [(argv, Path("runs/debug-x/console.log"))]
    state = read_state("debug-x")
    assert (state["argv"], state["pid"], state["status"], state["step"], state["error"]) == (argv, 4242, "starting", None, None)
    assert state["config_sha256"] == hashlib.sha256(Path(CONFIG).read_bytes()).hexdigest()
    assert state["git_commit"] == "abc123" and state["started_at"]
    out = capsys.readouterr().out
    for text in ("pid 4242", "runs/debug-x/console.log", "study status --run-id debug-x",
                 "study stop --run-id debug-x", "study resume --run-id debug-x"):
        assert text in out


def test_saved_argv_runs_the_cli_foreground_path():
    """The argv start saves (and resume relaunches) parses; here the run lock is held, so it exits at once."""
    recorded_start("debug-x", None, status="stopped")
    before = read_state("debug-x")
    with run_lock("debug-x"):
        r = subprocess.run(foreground_argv(CONFIG, "debug-x", [1, 2], "sample.json", 3),
                           capture_output=True, text=True, timeout=60, check=False)
    assert r.returncode != 0 and f"held by pid {os.getpid()}" in r.stderr
    assert read_state("debug-x") == before


def test_foreground_runs_the_pipeline_and_records_the_outcome(monkeypatch, keep_signal_handlers):
    seen = []
    def fake(name):
        def f():
            seen.append((name, read_state("debug-x")["status"], read_state("debug-x")["pid"]))
            return "finished"
        return f
    stages = {s: fake(s) for s in pipeline_steps([1])}
    monkeypatch.setattr(commands, "run_pipeline", lambda *a: pipeline.run_pipeline(*a, stages=stages))
    recorded_start("debug-x", None, status="starting")
    start(CONFIG, "debug-x", [1], None, None, foreground=True)
    assert seen == [(s, "running", os.getpid()) for s in ("run-1", "evaluate-1", "analyze")]
    state = read_state("debug-x")
    assert (state["status"], state["step"], state["error"]) == ("finished", "analyze", None)


def test_foreground_records_a_stop(monkeypatch, keep_signal_handlers):
    monkeypatch.setattr(commands, "run_pipeline", lambda *a: "stopped")
    start(CONFIG, "debug-x", [1], None, None, foreground=True)
    assert read_state("debug-x")["status"] == "stopped"


def test_foreground_records_a_failure_with_its_error(monkeypatch, keep_signal_handlers):
    def boom(*a):
        raise RuntimeError("sandbox unreachable")
    monkeypatch.setattr(commands, "run_pipeline", boom)
    with pytest.raises(RuntimeError):
        start(CONFIG, "debug-x", [1], None, None, foreground=True)
    state = read_state("debug-x")
    assert (state["status"], state["error"]) == ("failed", "RuntimeError: sandbox unreachable")


def test_foreground_started_directly_records_its_provenance(monkeypatch, keep_signal_handlers):
    monkeypatch.setattr(commands, "run_pipeline", lambda *a: "finished")
    monkeypatch.setattr(commands, "head_commit", lambda: "abc123")
    start(CONFIG, "debug-x", [1], None, None, foreground=True)
    state = read_state("debug-x")
    assert state["argv"] == foreground_argv(CONFIG, "debug-x", [1], None, None)
    assert state["git_commit"] == "abc123" and state["status"] == "finished"


# ---- stop -----------------------------------------------------------------------------------

def test_stop_sends_sigterm_and_marks_the_run_stopping(capsys):
    proc = fake_start_process("debug-x")
    try:
        recorded_start("debug-x", proc.pid)
        stop("debug-x", now=False)
        assert proc.wait(timeout=10) == -signal.SIGTERM
        assert read_state("debug-x")["status"] == "stopping"
        assert "step in flight" in capsys.readouterr().out
    finally:
        proc.kill()
        proc.wait()
        proc.stdout.close()


def test_stop_now_kills_the_process_group_and_the_run_containers(monkeypatch):
    killed = []
    monkeypatch.setattr(commands, "kill_containers", lambda engine, run_id: killed.append((engine, run_id)) or 1)
    code = ("import subprocess, sys, time; c = subprocess.Popen(['sleep', '30']); print(c.pid, flush=True); "
            "time.sleep(30)")
    proc = fake_start_process("debug-x", code)
    grandchild = int(proc.stdout.readline())
    try:
        recorded_start("debug-x", proc.pid)
        stop("debug-x", now=True)
        assert proc.wait(timeout=10) == -signal.SIGKILL
        wait_gone(grandchild)
        assert killed == [("docker", "debug-x")]
        assert read_state("debug-x")["status"] == "stopped"
    finally:
        proc.kill()
        proc.wait()
        proc.stdout.close()
        if is_alive(grandchild):
            os.kill(grandchild, signal.SIGKILL)


def test_a_real_detached_foreground_is_recognized_and_killed_with_its_group(tmp_runs):
    """`study start --foreground` as start launches it; it blocks reading its config (a FIFO) in run-1."""
    os.mkfifo("blocking.yaml")
    argv = foreground_argv("blocking.yaml", "debug-x", [1], None, None)
    update_state("debug-x", argv=argv, pid=None, status="starting")
    pid = launch_detached(argv, tmp_runs / "debug-x" / "console.log")
    try:
        deadline = time.monotonic() + 30
        while read_state("debug-x").get("step") != "run-1":
            assert time.monotonic() < deadline and is_alive(pid), (tmp_runs / "debug-x" / "console.log").read_text()
            time.sleep(0.05)
        assert read_state("debug-x")["status"] == "running" and read_state("debug-x")["pid"] == pid
        assert is_start_process(pid, "debug-x") and not is_start_process(pid, "debug-y")
        signal_stop(pid, now=True)
        wait_gone(pid)
    finally:
        if is_alive(pid):
            os.kill(pid, signal.SIGKILL)


def test_stop_never_signals_a_pid_that_is_not_the_runs_start_process():
    other = subprocess.Popen(["sleep", "30"])
    try:
        recorded_start("debug-x", other.pid)
        with pytest.raises(SystemExit, match="not `study start`"):
            stop("debug-x", now=True)
        assert other.poll() is None
        recorded_start("debug-y", None)
        with pytest.raises(SystemExit, match="not running"):
            stop("debug-y", now=False)
    finally:
        other.kill()
        other.wait()


# ---- resume ---------------------------------------------------------------------------------

@pytest.fixture
def fake_launch(monkeypatch):
    launched = []
    monkeypatch.setattr(commands, "launch_detached", lambda argv, log: launched.append(argv) or 4242)
    return launched


def test_resume_refuses_a_changed_config_for_main_runs(tmp_runs, fake_launch):
    for run_id in ("main", "pilot-02"):
        recorded_start(run_id, None, status="stopped", config_sha256="0" * 64, git_commit="abc123")
    with pytest.raises(SystemExit, match="changed"):
        resume("main")
    assert fake_launch == []
    resume("pilot-02")
    state = read_state("pilot-02")
    assert fake_launch == [state["argv"]]
    assert (state["status"], state["pid"]) == ("starting", 4242)


def main_run_started_at(first_commit: str) -> None:
    sha = hashlib.sha256(Path(CONFIG).read_bytes()).hexdigest()
    recorded_start("main", None, status="failed", config_sha256=sha, git_commit=first_commit,
                   error="RuntimeError: boom")


def test_resume_accepts_a_commit_that_touches_only_the_write_up(commit, fake_launch):
    main_run_started_at(commit({"src/a.py": "v1\n", "report/notes.md": "v1\n"}))
    commit({"report/notes.md": "v2\n", "proposal/proposal.tex": "v1\n", "README.md": "v1\n"})
    resume("main")
    state = read_state("main")
    assert fake_launch == [state["argv"]]
    assert (state["status"], state["error"]) == ("starting", None)


def test_resume_refuses_a_commit_that_touches_src_naming_the_path(commit, fake_launch):
    main_run_started_at(commit({"src/a.py": "v1\n", "report/notes.md": "v1\n"}))
    commit({"src/a.py": "v2\n", "report/notes.md": "v2\n"})
    with pytest.raises(SystemExit, match=r"refusing to resume run 'main': committed since `study start`: src/a\.py \(revert"):
        resume("main")
    assert fake_launch == []


def test_resume_refuses_when_nothing_was_started_or_it_still_runs(fake_launch):
    with pytest.raises(SystemExit, match="never started"):
        resume("debug-x")
    recorded_start("debug-x", os.getpid())
    with pytest.raises(SystemExit, match="still running"):
        resume("debug-x")
    assert fake_launch == []


# ---- progress and status --------------------------------------------------------------------

def write_jsonl(path: Path, records: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r) + "\n" for r in records))


def record(key: tuple, fields: tuple, minutes: float, **extra) -> dict:
    return {**dict(zip(fields, key)), "finished_at": at(minutes).isoformat(), **extra}


CALL, STEP, EVAL = ("task_id", "kind", "config", "run"), ("task_id", "input", "config", "run"), \
    ("task_id", "condition", "config", "run")


def synthetic_run_1(run_dir: Path) -> None:
    """t1: C0, a truncated S1 (done without B), A-oracle and B-oracle, all for baseline; t2: C0 only.
    Units complete at minutes 0, 10, 25, 30, 40; one eval key is recorded twice."""
    write_jsonl(run_dir / "calls.jsonl", [
        record(("t1", "C0", "baseline", 1), CALL, 0),
        record(("t1", "S1", "baseline", 1), CALL, 10, truncated=True, extraction="ok"),
        record(("t1", "BO", "baseline", 1), CALL, 30),
        record(("t2", "C0", "baseline", 1), CALL, 40),
    ])
    write_jsonl(run_dir / "annotations.jsonl", [record(("t1", "reference", None, 1), STEP, 20)])
    write_jsonl(run_dir / "transpiles.jsonl", [record(("t1", "reference", None, 1), STEP, 25)])
    write_jsonl(run_dir / "evals.jsonl", [
        record(("t1", "C0", "baseline", 1), EVAL, 50),
        record(("t1", "C0", "baseline", 1), EVAL, 55),
        record(("t1", "A_oracle", None, 1), EVAL, 60),
    ])


def test_progress_counts_units_evals_and_duplicates(tmp_runs):
    synthetic_run_1(tmp_runs / "main" / "run-1")
    cfg = {"configurations": {"baseline": {}, "thinking": {}}}
    assert progress("main", cfg, [1, 2], ["t1", "t2"]) == [
        RunProgress(run=1, units_done=5, units_total=14, evals_done=2, evals_total=22, duplicates=1,
                    last_activity=at(60), units_per_hour=6.0, evals_per_hour=12.0),
        RunProgress(run=2, units_done=0, units_total=14, evals_done=0, evals_total=22, duplicates=0,
                    last_activity=None, units_per_hour=None, evals_per_hour=None),
    ]


def test_units_per_hour_uses_the_last_50_units(tmp_runs):
    # 60 C0 units, one a minute for the first 10, then one every 2 minutes: the last 50 span 98 minutes
    minutes = list(range(10)) + [10 + 2 * i for i in range(50)]
    write_jsonl(tmp_runs / "main" / "run-1" / "calls.jsonl",
                [record((f"t{i}", "C0", "baseline", 1), CALL, m) for i, m in enumerate(minutes)])
    [p] = progress("main", {"configurations": {"baseline": {}}}, [1], [f"t{i}" for i in range(60)])
    assert p.units_done == 60 and p.units_per_hour == pytest.approx(49 * 60 / 98)


def test_render_status(tmp_runs):
    state = {"argv": [], "pid": os.getpid(), "status": "running", "step": "run-2",
             "started_at": "2026-10-23T08:00:00.000+00:00", "updated_at": "2026-10-23T11:58:30.000+00:00",
             "config_sha256": "0" * 64, "git_commit": "abc123", "error": None}
    runs = [RunProgress(1, 14, 14, 22, 22, 0, at(60), 6.0, 30.0),
            RunProgress(2, 5, 14, 0, 22, 1, at(178), 6.0, None)]
    assert render_status(state, runs, now=at(180)) == (
        f"status: running (pid {os.getpid()})\n"
        "step: run-2\n"
        "started 2026-10-23 08:00 UTC, updated 2026-10-23 11:58 UTC\n"
        "run-1: units 14/14, evals 22/22, duplicates: 0, last activity 2026-10-23 10:00 UTC (2 h 00 min ago)\n"
        "run-2: units 5/14, evals 0/22, duplicates: 1, last activity 2026-10-23 11:58 UTC (2 min ago)\n"
        "ETA run-2: 1 h 30 min (9 units left at 6.0 units/h)"
    )


def test_render_status_shows_a_dead_running_process_as_died_and_failures_with_their_error():
    gone = subprocess.Popen(["true"])
    gone.wait()
    runs = [RunProgress(1, 0, 14, 0, 22, 0, None, None, None)]
    died = render_status({"pid": gone.pid, "status": "running", "step": "evaluate-1"}, runs, now=at(0))
    assert died.splitlines()[0] == f"status: died (pid {gone.pid} exited without recording an outcome)"
    assert died.splitlines()[-1] == "run-1: units 0/14, evals 0/22, duplicates: 0, last activity -"
    failed = render_status({"pid": gone.pid, "status": "failed", "step": "run-1", "error": "RuntimeError: boom"},
                           runs, now=at(0))
    assert failed.splitlines()[:2] == ["status: failed: RuntimeError: boom", "step: run-1"]
    assert render_status(None, runs, now=at(0)).splitlines()[0] == "status: not started with `study start`"


def test_render_status_eta_while_evaluating():
    state = {"pid": os.getpid(), "status": "running", "step": "evaluate-1"}
    runs = [RunProgress(1, 14, 14, 12, 22, 0, at(0), 6.0, 30.0)]
    assert render_status(state, runs, now=at(0)).splitlines()[-1] == "ETA evaluate-1: 20 min (10 evals left at 30.0 evals/h)"
    runs = [RunProgress(1, 14, 14, 1, 22, 0, at(0), 6.0, None)]
    assert render_status(state, runs, now=at(0)).splitlines()[-1] == "ETA evaluate-1: not known yet"


def test_status_of_one_run_reads_its_tasks_and_records(tmp_runs, capsys):
    task = {"task_id": "", "source": "humaneval", "entry_point": "f", "cpp_prompt": "", "cpp_signature": "",
            "cpp_tests": "", "python_prompt": "", "reference_python": None, "python_tests": "", "cpp_name": "f"}
    write_jsonl(Path("data/tasks/tasks.jsonl"), [{**task, "task_id": t} for t in ("t1", "t2", "t3")])
    Path("sample.json").write_text(json.dumps({"task_ids": ["t1", "t2", "t3"]}))
    synthetic_run_1(tmp_runs / "debug-x" / "run-1")
    update_state("debug-x", argv=foreground_argv(CONFIG, "debug-x", [1], "sample.json", 2), pid=None,
                 status="stopped", step="evaluate-1", started_at=T0.isoformat())
    status("debug-x")
    out = capsys.readouterr().out
    assert out.splitlines()[0] == "run debug-x"
    assert "run-1: units 5/20, evals 2/32, duplicates: 1, last activity 2026-10-23 10:00 UTC" in out   # 2 tasks x 3 configs


def test_status_shows_the_process_state_when_the_tasks_cannot_be_read(capsys):
    update_state("debug-x", argv=foreground_argv(CONFIG, "debug-x", [1], None, None), pid=None, status="failed",
                 step="run-1", error="FileNotFoundError: no tasks")
    status("debug-x")
    lines = capsys.readouterr().out.splitlines()
    assert lines[:3] == ["run debug-x", "status: failed: FileNotFoundError: no tasks", "step: run-1"]
    assert lines[-1].startswith("progress unknown: ") and "data/tasks/tasks.jsonl" in lines[-1]


def test_status_without_an_id_lists_every_started_run(capsys):
    update_state("debug-x", pid=None, status="stopped", step="run-1")
    update_state("main", pid=None, status="running", step="evaluate-2")
    status(None)
    lines = capsys.readouterr().out.splitlines()
    assert [line.split(" updated ")[0] for line in lines] == ["debug-x: stopped, step run-1,", "main: died, step evaluate-2,"]


def test_parse_runs():
    assert parse_runs("1-3") == [1, 2, 3]
    assert parse_runs("2") == [2]
    assert parse_runs("1,3-4") == [1, 3, 4]
    with pytest.raises(SystemExit, match="--runs"):
        parse_runs("one")
