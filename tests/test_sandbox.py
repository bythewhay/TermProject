import sys
import time

import pytest

from transpile_study.shared.sandbox.driver import run_spec
from transpile_study.shared.sandbox.runner import DRIVER, Sandbox, SandboxError, Step, _collect

LIMITS = {"output_limit_bytes": 65536, "max_file_bytes": 16_777_216}


def step(name, argv, timeout_s=10, stop_on_failure=True):
    return {"name": name, "argv": argv, "timeout_s": timeout_s, "env": {}, "stop_on_failure": stop_on_failure}


def test_driver_stops_after_first_failing_step(tmp_path):
    result = run_spec({"steps": [step("a", ["sh", "-c", "exit 3"]), step("b", ["true"])], **LIMITS}, tmp_path)
    assert [s["name"] for s in result["steps"]] == ["a"]
    assert result["steps"][0]["exit_code"] == 3


def test_driver_continues_past_a_non_stopping_step(tmp_path):
    spec = {"steps": [step("a", ["false"], stop_on_failure=False), step("b", ["true"])], **LIMITS}
    assert [s["exit_code"] for s in run_spec(spec, tmp_path)["steps"]] == [1, 0]


def test_driver_kills_whole_process_group_on_timeout(tmp_path):
    start = time.monotonic()
    s = run_spec({"steps": [step("t", ["sh", "-c", "sleep 30 & sleep 30"], timeout_s=1)], **LIMITS}, tmp_path)["steps"][0]
    assert s["timed_out"] and s["exit_code"] is None
    assert time.monotonic() - start < 5


def test_driver_keeps_only_the_tail_of_runaway_output(tmp_path):
    code = "import sys; sys.stdout.buffer.write(b'x' * 50_000_000 + b'\\xffEND')"
    spec = {"steps": [step("o", [sys.executable, "-c", code])], "output_limit_bytes": 1000, "max_file_bytes": 100_000_000}
    s = run_spec(spec, tmp_path)["steps"][0]
    assert len(s["stdout"]) <= 1000 and s["stdout"].endswith("�END")


def test_driver_caps_written_file_size(tmp_path):
    spec = {"steps": [step("w", ["sh", "-c", "head -c 10000000 /dev/zero > out.bin"])],
            "output_limit_bytes": 1000, "max_file_bytes": 1_000_000}
    s = run_spec(spec, tmp_path)["steps"][0]
    assert s["exit_code"] != 0 and (tmp_path / "out.bin").stat().st_size <= 1_000_000


CFG = {"engine": "docker", "image": "img", "network": "none", "memory": "2g", "cpus": 1, "pids_limit": 256,
       "output_limit_bytes": 65536, "max_file_bytes": 16777216, "timeouts_s": {}}


def test_argv_isolates_and_labels_the_container(tmp_path):
    argv = Sandbox(CFG, label="main").argv(tmp_path, "ts-x")
    for pair in (["--network", "none"], ["--memory", "2g"], ["--memory-swap", "2g"], ["--cpus", "1"],
                 ["--pids-limit", "256"], ["--cap-drop", "ALL"], ["--security-opt", "no-new-privileges"],
                 ["--name", "ts-x"], ["-v", f"{tmp_path}:/work"], ["--label", "transpile-study.run=main"]):
        assert any(argv[i:i + 2] == pair for i in range(len(argv)))
    assert "--rm" in argv and any(a.endswith("/driver/driver.py:ro") for a in argv)


def test_outer_timeout_kills_the_container(tmp_path):
    fake = tmp_path / "engine"
    fake.write_text('#!/bin/sh\nif [ "$1" = kill ]; then echo "$2" > "$(dirname "$0")/killed"; exit 0; fi\n'
                    'exec sleep 30\n')
    fake.chmod(0o755)
    with pytest.raises(SandboxError):
        Sandbox({**CFG, "engine": str(fake)}, grace_s=0.5).run({}, [Step("s", ["true"], timeout_s=0.5)])
    assert (tmp_path / "killed").read_text().startswith("ts-")


def test_a_hung_kill_does_not_hang_the_run(tmp_path, monkeypatch):
    from transpile_study.shared.sandbox import runner
    monkeypatch.setattr(runner, "KILL_TIMEOUT_S", 0.5)
    fake = tmp_path / "engine"
    fake.write_text("#!/bin/sh\nexec sleep 30\n")   # `run` outlives its timeout, and so would `kill`
    fake.chmod(0o755)
    start = time.monotonic()
    with pytest.raises(SandboxError, match="outer timeout"):
        Sandbox({**CFG, "engine": str(fake)}, grace_s=0.5).run({}, [Step("s", ["true"], timeout_s=0.5)])
    assert time.monotonic() - start < 10


@pytest.mark.sandbox
def test_sandbox_round_trips_files(sandbox):
    r = sandbox.run({"in.txt": "hi"}, [Step("cp", ["cp", "in.txt", "out.txt"], 5)], collect=["out.txt", "missing"])
    assert r.files == {"out.txt": "hi"} and r.steps[0].exit_code == 0


@pytest.mark.sandbox
def test_sandbox_has_no_network(sandbox):
    probe = "import socket; socket.create_connection(('1.1.1.1', 53), timeout=3)"
    assert sandbox.run({}, [Step("net", ["python3", "-c", probe], 10)]).steps[0].exit_code != 0


@pytest.mark.sandbox
def test_sandbox_has_no_capabilities_and_no_new_privileges(sandbox):
    r = sandbox.run({}, [Step("status", ["cat", "/proc/self/status"], 5)])
    status = dict(line.split(":\t", 1) for line in r.steps[0].stdout.splitlines() if ":\t" in line)
    assert {k: status[k].strip() for k in ("CapEff", "CapBnd", "NoNewPrivs")} == {
        "CapEff": "0000000000000000", "CapBnd": "0000000000000000", "NoNewPrivs": "1"}


def test_collect_ignores_symlinks_out_of_the_work_dir(tmp_path):
    secret = tmp_path / "secret.txt"
    secret.write_text("host data")
    work = tmp_path / "work"
    work.mkdir()
    (work / "ok.txt").write_text("fine")
    (work / "leak.txt").symlink_to(secret)
    assert _collect(work, ["ok.txt", "leak.txt"]) == {"ok.txt": "fine"}


def test_run_does_not_leak_host_files_through_symlinks(tmp_path):
    secret = tmp_path / "secret.txt"
    secret.write_text("host data")
    fake = tmp_path / "engine"  # runs the driver on the host against the -v work dir
    fake.write_text(
        '#!/bin/sh\nfor a in "$@"; do case "$a" in *:/work) w="${a%:/work}";; esac; done\n'
        f'cd "$w" && exec {sys.executable} {DRIVER} "$w/spec.json"\n')
    fake.chmod(0o755)
    r = Sandbox({**CFG, "engine": str(fake)}).run(
        {}, [Step("ln", ["ln", "-s", str(secret), "out.txt"], 5)], collect=["out.txt"])
    assert r.steps[0].exit_code == 0 and r.files == {}


def _fake_engine(tmp_path, body):
    fake = tmp_path / "engine"
    fake.write_text("#!/bin/sh\n" + body)
    fake.chmod(0o755)
    return {**CFG, "engine": str(fake)}


def test_describe_reports_versions(tmp_path):
    cfg = _fake_engine(tmp_path, 'if [ "$2" = inspect ]; then echo sha256:abc; else echo "tool 1.0"; fi\n')
    d = Sandbox(cfg, label="main").describe()
    assert d["image_id"] == "sha256:abc" and d["versions"]["py2many"] == "tool 1.0"


def test_describe_raises_on_failed_inspect(tmp_path):
    cfg = _fake_engine(tmp_path, "echo 'permission denied' >&2; exit 1\n")
    with pytest.raises(SandboxError, match="permission denied"):
        Sandbox(cfg).describe()


def test_describe_raises_on_empty_version_output(tmp_path):
    cfg = _fake_engine(tmp_path, 'if [ "$2" = inspect ]; then echo sha256:abc; fi\n')
    with pytest.raises(SandboxError):
        Sandbox(cfg).describe()


class Flaky:
    """Raises the given errors in turn, then returns "ok"."""
    def __init__(self, *errors):
        self.errors, self.calls = list(errors), 0

    def __call__(self):
        self.calls += 1
        if self.errors:
            raise self.errors.pop(0)
        return "ok"


@pytest.fixture
def no_backoff(monkeypatch):
    from transpile_study.shared.sandbox import runner
    waits = []
    monkeypatch.setattr(runner.time, "sleep", waits.append)
    return waits


def test_retry_sandbox_retries_a_transient_sandbox_error(no_backoff, capsys):
    from transpile_study.shared.sandbox.runner import RETRY_ATTEMPTS, retry_sandbox
    fn = Flaky(SandboxError("docker hiccup"), SandboxError("again"))
    assert RETRY_ATTEMPTS == 3
    assert retry_sandbox(fn, "t1 C0") == "ok" and fn.calls == 3
    assert len(no_backoff) == 2 and 0 < no_backoff[0] < no_backoff[1] <= 30   # short, growing backoff
    assert "t1 C0: docker hiccup; retrying" in capsys.readouterr().err


def test_retry_sandbox_gives_up_after_three_attempts(no_backoff):
    from transpile_study.shared.sandbox.runner import retry_sandbox
    fn = Flaky(*[SandboxError(f"down {i}") for i in range(3)])
    with pytest.raises(SandboxError, match="down 2"):
        retry_sandbox(fn, "x")
    assert fn.calls == 3


def test_retry_sandbox_does_not_retry_other_errors(no_backoff):
    from transpile_study.shared.sandbox.runner import retry_sandbox
    fn = Flaky(ValueError("deterministic"))
    with pytest.raises(ValueError):
        retry_sandbox(fn, "x")
    assert fn.calls == 1 and no_backoff == []
