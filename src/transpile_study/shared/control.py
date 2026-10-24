"""Stop flag and locks for long-running commands."""
from __future__ import annotations

import fcntl
import os
import signal
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Self


class StopFlag:
    def __init__(self) -> None:
        self._event = threading.Event()

    def install(self) -> None:
        """SIGTERM and the first SIGINT set the flag; a second SIGINT raises KeyboardInterrupt."""
        def on_term(signum, frame):
            self._event.set()

        def on_int(signum, frame):
            if self._event.is_set():
                raise KeyboardInterrupt
            self._event.set()

        signal.signal(signal.SIGTERM, on_term)
        signal.signal(signal.SIGINT, on_int)

    def set(self) -> None:
        self._event.set()

    def is_set(self) -> bool:
        return self._event.is_set()


class Incomplete(str):
    """A stage's result when some items failed and stay unrecorded: equal to "incomplete", and it
    carries how many failed (`study evaluate` returns it; the pipeline fails on it)."""

    failed: int

    def __new__(cls, failed: int) -> Self:
        result = super().__new__(cls, "incomplete")
        result.failed = failed
        return result


class LockHeld(RuntimeError):
    pass


@contextmanager
def hold_lock(path: Path) -> Iterator[None]:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a+") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            f.seek(0)
            holder = f.read().strip() or "unknown"
            raise LockHeld(f"{path} is held by pid {holder}") from None
        f.seek(0)
        f.truncate()
        f.write(str(os.getpid()))
        f.flush()
        try:
            yield
        finally:
            fcntl.flock(f, fcntl.LOCK_UN)


def run_lock(run_id: str):
    """runs/<id>/.lock: one process per run id."""
    return hold_lock(Path("runs") / run_id / ".lock")


def gpu_lock():
    """runs/.gpu.lock: one GPU job at a time."""
    return hold_lock(Path("runs") / ".gpu.lock")
