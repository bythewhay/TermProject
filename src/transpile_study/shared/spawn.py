"""Child processes that a terminal Ctrl-C does not reach.

The terminal sends SIGINT to its whole foreground process group. A child in that group (the
llama server, a `docker run` client) would die with the step in flight, although the parent's
StopFlag means "finish this step, then stop". A child in its own session never sees it.
"""
from __future__ import annotations

import ctypes
import os
import signal
import sys
from collections.abc import Callable
from typing import Any

PR_SET_PDEATHSIG = 1   # <linux/prctl.h>


def own_session(die_with_parent: bool = False) -> dict[str, Any]:
    """Keyword arguments for subprocess.Popen / subprocess.run: start the child in a new session.

    With `die_with_parent` (Linux), the child also gets SIGTERM when its parent dies, even by
    SIGKILL, so it cannot be orphaned (e.g. a llama server holding the GPU). The kernel sends the
    signal when the *thread* that spawned the child exits, so spawn it from a thread that lives as
    long as the child should (the main thread, for the llama server).
    """
    kwargs: dict[str, Any] = {"start_new_session": True}
    if die_with_parent and sys.platform.startswith("linux"):
        kwargs["preexec_fn"] = _pdeathsig_setter(os.getpid())
    return kwargs


def _pdeathsig_setter(parent: int) -> Callable[[], None]:
    prctl = ctypes.CDLL(None, use_errno=True).prctl   # resolved before the fork, not in the child

    def set_pdeathsig() -> None:   # runs in the child between fork and exec
        if prctl(PR_SET_PDEATHSIG, signal.SIGTERM, 0, 0, 0) != 0:
            raise OSError(ctypes.get_errno(), "prctl(PR_SET_PDEATHSIG) failed")
        if os.getppid() != parent:   # the parent died before prctl took effect
            os.kill(os.getpid(), signal.SIGTERM)

    return set_pdeathsig
