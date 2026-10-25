"""The detached `study start --foreground` process: launching, checking and signalling it, and its containers."""
from __future__ import annotations

import os
import signal
import subprocess
import warnings
from itertools import pairwise
from pathlib import Path

from transpile_study.shared.sandbox.runner import KILL_TIMEOUT_S

CONTAINER_LABEL = "transpile-study.run"   # Sandbox labels each container with its run id


def launch_detached(argv: list[str], log_path: Path) -> int:
    """Start `argv` in a new session, so closing the terminal does not reach it; stdout and stderr are
    appended to `log_path`, stdin is /dev/null. Returns the pid, which leads its own process group."""
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with open(log_path, "ab") as log, open(os.devnull, "rb") as devnull, warnings.catch_warnings():
        warnings.simplefilter("ignore", ResourceWarning)   # the child is meant to outlive its Popen object
        return subprocess.Popen(argv, stdin=devnull, stdout=log, stderr=subprocess.STDOUT,
                                start_new_session=True).pid


def is_alive(pid: int) -> bool:
    """The process exists and is not a zombie (an exited child its parent has not reaped yet)."""
    try:
        stat = Path(f"/proc/{pid}/stat").read_text()
    except OSError:
        return False
    return stat.rpartition(")")[2].split()[0] != "Z"   # the state field follows "(comm)"


def is_start_process(pid: int, run_id: str) -> bool:
    """`pid` is alive and its command line is `study … start … --run-id <run_id>`, so a pid the kernel
    has reused for another process is never signalled."""
    try:
        args = [a.decode(errors="replace") for a in Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0") if a]
    except OSError:
        return False
    study = any(a == "transpile_study.cli" or Path(a).name == "study" for a in args)
    run = f"--run-id={run_id}" in args or any(a == "--run-id" and b == run_id for a, b in pairwise(args))
    return study and "start" in args and run and is_alive(pid)


def signal_stop(pid: int, now: bool) -> bool:
    """SIGTERM: the StopFlag finishes the step in flight. With `now`, SIGKILL to the whole process group;
    the llama server, in its own session, dies with the study process (PR_SET_PDEATHSIG).
    False if the process had already exited."""
    try:
        if not now:
            os.kill(pid, signal.SIGTERM)
        elif os.getpgid(pid) == pid:   # launched by `study start`: it leads its own process group
            os.killpg(pid, signal.SIGKILL)
        else:                          # run with --foreground from a shell: kill only the process itself
            os.kill(pid, signal.SIGKILL)
    except ProcessLookupError:
        return False
    return True


def kill_containers(engine: str, run_id: str) -> int:
    """`<engine> kill` every container labeled with this run id; returns how many there were.
    Each engine call is bounded by KILL_TIMEOUT_S, so a hung engine cannot hang `study stop --now`."""
    try:
        r = subprocess.run([engine, "ps", "-q", "--filter", f"label={CONTAINER_LABEL}={run_id}"],
                           capture_output=True, text=True, check=False, timeout=KILL_TIMEOUT_S)
    except subprocess.TimeoutExpired:
        raise SystemExit(f"{engine} ps did not answer within {KILL_TIMEOUT_S:g} s, "
                         "so the run's containers may still be running") from None
    if r.returncode != 0:
        raise SystemExit(f"{engine} ps failed, so the run's containers may still be running: {r.stderr.strip()}")
    ids = r.stdout.split()
    if ids:
        try:   # check=False: one may have just exited
            subprocess.run([engine, "kill", *ids], capture_output=True, check=False, timeout=KILL_TIMEOUT_S)
        except subprocess.TimeoutExpired:
            raise SystemExit(f"{engine} kill did not finish within {KILL_TIMEOUT_S:g} s; "
                             f"these containers may still be running: {' '.join(ids)}") from None
    return len(ids)
