"""`study start / stop / resume / status`: run the whole pipeline in the background and control it.

`start` records the run in runs/<id>/control.json and launches `study start … --foreground` detached
(output appended to runs/<id>/console.log). That process holds run_lock and walks the pipeline;
`stop` signals it, `resume` relaunches the saved command, and `status` reads the run's records.
"""
from __future__ import annotations

import os
import sys
import time
from collections.abc import Sequence
from datetime import datetime, timezone
from pathlib import Path

import yaml

from transpile_study.control.components.pipeline import config_sha256, frozen_drift, run_pipeline
from transpile_study.control.components.process import (
    is_alive, is_start_process, kill_containers, launch_detached, signal_stop,
)
from transpile_study.control.components.progress import process_state, progress, render_status, status_line
from transpile_study.control.components.state import LIVE, control_path, read_state, update_state, update_state_if
from transpile_study.shared.config import load_config
from transpile_study.shared.control import LockHeld, StopFlag, run_lock
from transpile_study.shared.git import SCRATCH_PREFIXES, head_commit, require_clean_tree
from transpile_study.shared.records import now_iso
from transpile_study.shared.tasks import select_tasks

DEFAULT_CONFIG = "configs/experiment.yaml"
KILL_WAIT_S = 10.0   # how long `stop --now` waits for the killed process to be gone


def start(config_path: str, run_id: str, runs: Sequence[int] | None, sample: str | None, limit: int | None,
          foreground: bool) -> None:
    """Launch the pipeline detached, or (`foreground`) walk it in this process. `runs` defaults to 1..cfg["runs"]."""
    runs = list(runs) if runs else list(range(1, load_config(config_path)["runs"] + 1))
    argv = foreground_argv(config_path, run_id, runs, sample, limit)
    if foreground:
        _run_foreground(config_path, run_id, runs, sample, limit, argv)
        return
    state = read_state(run_id)
    if _running(run_id, state):
        raise SystemExit(f"run '{run_id}' is already running (pid {state['pid']}); "
                         f"see `study status --run-id {run_id}`")
    _refuse_restart(run_id)
    require_clean_tree(run_id, allow_dirty=False)
    _require_lock_free(run_id)
    _record_start(run_id, argv, config_path)
    _launch(run_id, argv, "started")


def stop(run_id: str, now: bool) -> None:
    """SIGTERM (the step in flight finishes first), or with `now` SIGKILL to the process group and the run's
    containers. With `now`, a run that died also has its leftover containers killed."""
    state = read_state(run_id)
    if state is None:
        raise SystemExit(f"run '{run_id}' was never started with `study start` (no {control_path(run_id)})")
    pid, shown = state.get("pid"), process_state(run_id, state)
    if now and shown == "died":
        killed = kill_containers(_engine(state), run_id)
        _set_if_live(run_id, pid, LIVE, status="stopped")
        print(f"run '{run_id}' had already died; killed {killed} leftover container(s)")
        return
    if shown not in LIVE:
        raise SystemExit(f"run '{run_id}' is not running (status: {shown})")
    if not is_start_process(pid, run_id):
        raise SystemExit(f"pid {pid} is not `study start` for run '{run_id}' (the run's process exited and the pid "
                         "was reused); not signalling it")
    if not now:
        # compare-and-set before the signal: never overwrite an outcome the process recorded meanwhile
        if not _set_if_live(run_id, pid, ("starting", "running"), status="stopping"):
            raise SystemExit(f"run '{run_id}' is {process_state(run_id, read_state(run_id))} now; not signalling it")
        if not signal_stop(pid, now=False):
            print(f"pid {pid} had already exited")
            return
        print(f"sent SIGTERM to pid {pid}: run '{run_id}' exits after the step in flight (up to about 3 minutes); "
              f"`study status --run-id {run_id}` shows when it has stopped")
        return
    signalled = signal_stop(pid, now=True)
    if not _wait_gone(pid, KILL_WAIT_S):
        raise SystemExit(f"pid {pid} is still alive {KILL_WAIT_S:g} s after SIGKILL; status left as {shown}; "
                         "run `study stop --now` again")
    if signalled:
        _set_if_live(run_id, pid, LIVE, status="stopped")
    killed = kill_containers(_engine(state), run_id)
    if not signalled:
        print(f"pid {pid} had already exited (status: {process_state(run_id, read_state(run_id))}); "
              f"killed {killed} container(s)")
        return
    print(f"killed pid {pid} (with the llama server) and {killed} container(s); "
          f"the step in flight is redone by `study resume --run-id {run_id}`")


def resume(run_id: str) -> None:
    """Relaunch the saved command; a main run must still have the config and frozen paths it started with
    (frozen_drift, Decision 15)."""
    state = read_state(run_id)
    if not state or not state.get("argv"):
        raise SystemExit(f"nothing to resume: run '{run_id}' was never started with `study start`")
    if _running(run_id, state):
        raise SystemExit(f"run '{run_id}' is still running (pid {state['pid']}); `study stop --run-id {run_id}` first")
    if drift := frozen_drift(run_id, _options(state["argv"])[0]):
        raise SystemExit(f"refusing to resume run '{run_id}': {drift} (revert the change, or start a new run id)")
    _require_lock_free(run_id)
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
        print(render_status(run_id, state, [], now))
        print(f"progress unknown: {e}")
        return
    print(render_status(run_id, state, progress(run_id, cfg, runs, task_ids), now))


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


def _option(argv: list[str], flag: str) -> str | None:
    return argv[argv.index(flag) + 1] if flag in argv else None


def _options(argv: list[str]) -> tuple[str, list[int], str | None, int | None]:
    """(config, runs, sample, limit) of a saved foreground_argv."""
    limit = _option(argv, "--limit")
    return (_option(argv, "--config"), parse_runs(_option(argv, "--runs")), _option(argv, "--sample"),
            None if limit is None else int(limit))


def _engine(state: dict) -> str:
    """The sandbox engine of the run's saved config; "docker" when that config cannot be read."""
    try:
        return load_config(_option(state.get("argv") or [], "--config") or DEFAULT_CONFIG)["sandbox"]["engine"]
    except (OSError, KeyError, TypeError, yaml.YAMLError):
        return "docker"


def _set_if_live(run_id: str, pid: int | None, statuses: Sequence[str], **fields) -> bool:
    """Write `fields` only if the run still has this pid and one of these statuses."""
    def expect(state: dict) -> bool:
        return state.get("pid") == pid and state.get("status") in statuses
    return update_state_if(run_id, expect, **fields) is not None


def _refuse_restart(run_id: str) -> None:
    """A main run id starts once: starting it again would record a new commit and config for old records."""
    if run_id.startswith(SCRATCH_PREFIXES):
        return
    run_dir = Path("runs") / run_id
    if control_path(run_id).exists() or any(run_dir.rglob("*.jsonl")):
        raise SystemExit(f"run '{run_id}' was already started ({run_dir} exists); continue it with "
                         f"`study resume --run-id {run_id}`, or use a new run id")


def _require_lock_free(run_id: str) -> None:
    """Fail now, rather than in the launched child, if another process holds the run lock."""
    try:
        with run_lock(run_id):
            pass
    except LockHeld as e:
        raise SystemExit(f"run '{run_id}' is in use: {e}") from None


def _running(run_id: str, state: dict | None) -> bool:
    """A live status whose process is still `study start` for this run (not just any process with its pid)."""
    return process_state(run_id, state) in LIVE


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
                _refuse_restart(run_id)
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


def _wait_gone(pid: int, timeout_s: float) -> bool:
    """True once the process is gone; False if it is still alive after timeout_s."""
    deadline = time.monotonic() + timeout_s
    while is_alive(pid):
        if time.monotonic() > deadline:
            return False
        time.sleep(0.05)
    return True
