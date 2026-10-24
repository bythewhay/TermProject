"""`study start / stop / resume / status`: run the whole pipeline in the background and control it.

`start` records the run in runs/<id>/control.json and launches `study start … --foreground` detached
(output appended to runs/<id>/console.log). That process holds run_lock and walks the pipeline;
`stop` signals it, `resume` relaunches the saved command, and `status` reads the run's records.
"""
from __future__ import annotations

import hashlib
import os
import sys
import time
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path

from transpile_study.control.components.pipeline import run_pipeline
from transpile_study.control.components.process import (
    is_alive, is_start_process, kill_containers, launch_detached, signal_stop,
)
from transpile_study.control.components.progress import process_state, progress, render_status, status_line
from transpile_study.control.components.state import LIVE, control_path, read_state, update_state
from transpile_study.shared.config import load_config
from transpile_study.shared.control import LockHeld, StopFlag, run_lock
from transpile_study.shared.git import SCRATCH_PREFIXES, frozen_changes, head_commit, require_clean_tree
from transpile_study.shared.records import now_iso
from transpile_study.shared.tasks import select_tasks

DEFAULT_CONFIG = "configs/experiment.yaml"


def start(config_path: str, run_id: str, runs: Sequence[int] | None, sample: str | None, limit: int | None,
          foreground: bool) -> None:
    """Launch the pipeline detached, or (`foreground`) walk it in this process. `runs` defaults to 1..cfg["runs"]."""
    runs = list(runs) if runs else list(range(1, load_config(config_path)["runs"] + 1))
    argv = foreground_argv(config_path, run_id, runs, sample, limit)
    if foreground:
        _run_foreground(config_path, run_id, runs, sample, limit, argv)
        return
    state = read_state(run_id)
    if _running(state):
        raise SystemExit(f"run '{run_id}' is already running (pid {state['pid']}); "
                         f"see `study status --run-id {run_id}`")
    require_clean_tree(run_id, allow_dirty=False)
    _record_start(run_id, argv, config_path)
    _launch(run_id, argv, "started")


def stop(run_id: str, now: bool) -> None:
    """SIGTERM (the step in flight finishes first), or with `now` SIGKILL to the process group and the run's containers."""
    state = read_state(run_id)
    if state is None:
        raise SystemExit(f"run '{run_id}' was never started with `study start` (no {control_path(run_id)})")
    if not _running(state):
        raise SystemExit(f"run '{run_id}' is not running (status: {process_state(state)})")
    pid = state["pid"]
    if not is_start_process(pid, run_id):
        raise SystemExit(f"pid {pid} is not `study start` for run '{run_id}' (the run's process exited and the pid "
                         "was reused); not signalling it")
    if not now:
        update_state(run_id, status="stopping")   # before the signal, so it cannot overwrite the final "stopped"
        signal_stop(pid, now=False)
        print(f"sent SIGTERM to pid {pid}: run '{run_id}' exits after the step in flight (up to about 3 minutes); "
              f"`study status --run-id {run_id}` shows when it has stopped")
        return
    engine = load_config(_options(state["argv"])[0])["sandbox"]["engine"]
    signal_stop(pid, now=True)
    _wait_gone(pid)
    try:
        killed = kill_containers(engine, run_id)
    finally:
        update_state(run_id, status="stopped")
    print(f"killed pid {pid} (with the llama server) and {killed} container(s); "
          f"the step in flight is redone by `study resume --run-id {run_id}`")


def resume(run_id: str) -> None:
    """Relaunch the saved command. A main run must still have the config it started with, and no commit since
    may touch FROZEN_PATHS (Decision 15)."""
    state = read_state(run_id)
    if not state or not state.get("argv"):
        raise SystemExit(f"nothing to resume: run '{run_id}' was never started with `study start`")
    if _running(state):
        raise SystemExit(f"run '{run_id}' is still running (pid {state['pid']}); `study stop --run-id {run_id}` first")
    if not run_id.startswith(SCRATCH_PREFIXES):
        config = _options(state["argv"])[0]
        if config_sha256(config) != state.get("config_sha256"):
            raise SystemExit(f"refusing to resume run '{run_id}': {config} changed since `study start`; "
                             "restore it, or start a new run id")
        if changed := frozen_changes(state.get("git_commit") or "(no commit recorded)"):
            raise SystemExit(f"refusing to resume run '{run_id}': changed since `study start`: {' '.join(changed)} "
                             "(revert them, or start a new run id)")
    update_state(run_id, status="starting", error=None)
    _launch(run_id, state["argv"], "resumed")


def status(run_id: str | None) -> None:
    """One run's process state and progress per run, or one line per started run."""
    now = datetime.now(timezone.utc)
    if run_id is None:
        paths = sorted(Path("runs").glob("*/control.json"))
        if not paths:
            print("no run was started with `study start`")
        for path in paths:
            print(status_line(path.parent.name, read_state(path.parent.name)))
        return
    state = read_state(run_id)
    if state is None and not (Path("runs") / run_id).is_dir():
        raise SystemExit(f"no run '{run_id}' (runs/{run_id} does not exist)")
    if state and state.get("argv"):
        config, runs, sample, limit = _options(state["argv"])
    else:   # run with `study run` / `study evaluate` directly
        config, sample, limit = DEFAULT_CONFIG, None, None
        runs = list(range(1, load_config(config)["runs"] + 1))
    cfg = load_config(config)
    print(f"run {run_id}")
    try:
        task_ids = [t.task_id for t in select_tasks(cfg["dataset"]["tasks_file"], sample, limit)]
    except FileNotFoundError as e:   # e.g. a run that failed because the dataset is not built yet
        print(render_status(state, [], now))
        print(f"progress unknown: {e}")
        return
    print(render_status(state, progress(run_id, cfg, runs, task_ids), now))


# ---- helpers --------------------------------------------------------------------------------

def parse_runs(text: str) -> list[int]:
    """"1-3" -> [1, 2, 3]; "2" -> [2]; "1,3-4" -> [1, 3, 4]."""
    runs: list[int] = []
    try:
        for part in text.split(","):
            first, _, last = part.partition("-")
            runs += range(int(first), int(last or first) + 1)
    except ValueError:
        runs = []
    if not runs:
        raise SystemExit(f"--runs: expected run numbers such as 1-3 or 1,3, got {text!r}")
    return runs


def foreground_argv(config_path: str, run_id: str, runs: Sequence[int], sample: str | None,
                    limit: int | None) -> list[str]:
    """The command `start` launches detached and `resume` relaunches."""
    argv = [sys.executable, "-m", "transpile_study.cli", "start", "--config", config_path, "--run-id", run_id,
            "--runs", ",".join(map(str, runs))]
    if sample:
        argv += ["--sample", sample]
    if limit is not None:
        argv += ["--limit", str(limit)]
    return argv + ["--foreground"]


def _options(argv: list[str]) -> tuple[str, list[int], str | None, int | None]:
    """(config, runs, sample, limit) of a saved foreground_argv."""
    def value(flag: str) -> str | None:
        return argv[argv.index(flag) + 1] if flag in argv else None
    limit = value("--limit")
    return value("--config"), parse_runs(value("--runs")), value("--sample"), None if limit is None else int(limit)


def config_sha256(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _running(state: dict | None) -> bool:
    """A live status whose process is still alive."""
    return process_state(state) in LIVE


def _record_start(run_id: str, argv: list[str], config_path: str) -> None:
    update_state(run_id, argv=argv, pid=None, status="starting", step=None, started_at=now_iso(),
                 config_sha256=config_sha256(config_path), git_commit=head_commit(), error=None)


def _launch(run_id: str, argv: list[str], verb: str) -> None:
    log = Path("runs") / run_id / "console.log"
    pid = launch_detached(argv, log)
    update_state(run_id, pid=pid)
    print(f"{verb} run '{run_id}' in the background (pid {pid})\n"
          f"  log:    {log}   (follow it with: tail -f {log})\n"
          f"  status: study status --run-id {run_id}\n"
          f"  stop:   study stop --run-id {run_id}   (after the step in flight; --now kills it at once)\n"
          f"  resume: study resume --run-id {run_id}")


def _run_foreground(config_path: str, run_id: str, runs: list[int], sample: str | None, limit: int | None,
                    argv: list[str]) -> None:
    """Hold run_lock and walk the pipeline, recording running, then finished / stopped / failed."""
    stop_flag = StopFlag()
    stop_flag.install()
    try:
        with run_lock(run_id):
            if not (read_state(run_id) or {}).get("argv"):   # run with --foreground by hand, not launched by start
                _record_start(run_id, argv, config_path)
            update_state(run_id, pid=os.getpid(), status="running", error=None)
            try:
                result = run_pipeline(config_path, run_id, runs, sample, limit, stop_flag)
            except BaseException as e:
                update_state(run_id, status="failed", error=f"{type(e).__name__}: {e}")
                raise
            update_state(run_id, status=result)
    except LockHeld as e:   # another process holds this run id (or the GPU)
        raise SystemExit(str(e)) from None
    print(f"pipeline {result}", flush=True)


def _wait_gone(pid: int, timeout_s: float = 10.0) -> None:
    deadline = time.monotonic() + timeout_s
    while is_alive(pid) and time.monotonic() < deadline:
        time.sleep(0.05)
