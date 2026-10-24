"""runs/<id>/control.json: what `study start` launched and how far it got.

Fields: argv (the foreground command, relaunched by resume), pid, status (starting | running |
stopping | stopped | finished | failed), step, started_at, updated_at, config_sha256, git_commit,
error. The launcher, the foreground process and `study stop`
all update it, so each update is a locked read-modify-write, and the file is replaced atomically
(tmp file + os.replace) so a reader never sees half of it.
"""
from __future__ import annotations

import fcntl
import json
import os
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path

from transpile_study.shared.records import now_iso

LIVE =("starting", "running", "stopping")   # a process should exist for these


def control_path(run_id: str) -> Path:
    return Path("runs") / run_id / "control.json"


def read_state(run_id: str) -> dict | None:
    path = control_path(run_id)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def update_state(run_id: str, **fields) -> dict:
    """Merge `fields` into control.json (created if missing), stamp updated_at, and return the new state."""
    return _update(run_id, fields, None)


def update_state_if(run_id: str, expect: Callable[[dict], bool], **fields) -> dict | None:
    """update_state, but only if expect(current state) holds, checked under the same lock (compare-and-set);
    None, with nothing written, otherwise."""
    return _update(run_id, fields, expect)


def _update(run_id: str, fields: dict, expect: Callable[[dict], bool] | None) -> dict | None:
    path = control_path(run_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    with _locked(path.parent):
        current = read_state(run_id) or {}
        if expect is not None and not expect(current):
            return None
        state = {**current, **fields, "updated_at": now_iso()}
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp, path)
    return state


@contextmanager
def _locked(directory: Path) -> Iterator[None]:
    """An exclusive flock on the run directory itself, so no lock file is left behind."""
    fd = os.open(directory, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)
