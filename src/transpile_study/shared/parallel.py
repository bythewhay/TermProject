"""Bounded worker pool for dataset preparation and evaluation."""
from __future__ import annotations

import sys
import traceback
from collections.abc import Callable, Iterable
from concurrent.futures import FIRST_COMPLETED, Future, ThreadPoolExecutor, wait
from typing import TypeVar

from .control import StopFlag

T = TypeVar("T")
R = TypeVar("R")


def run_parallel(items: Iterable[T], fn: Callable[[T], R], workers: int,
                 on_result: Callable[[T, R], None], stop: StopFlag | None = None) -> int:
    """Run fn over items with at most `workers` in flight; on_result runs in the calling thread.

    A failing item is printed and left unrecorded. Once `stop` is set no new item starts and in-flight
    items finish. Returns the number of items not started.
    """
    workers = max(1, workers)
    it = iter(items)
    pending: dict[Future, T] = {}

    def drain(block: bool) -> None:
        done, _ = wait(pending, return_when=FIRST_COMPLETED) if block else wait(pending, timeout=0)
        for fut in done:
            item = pending.pop(fut)
            try:
                result = fut.result()
            except Exception:
                print(f"item {item!r} failed:\n{traceback.format_exc()}", file=sys.stderr)
                continue
            on_result(item, result)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        while not (stop and stop.is_set()):
            if len(pending) >= workers:
                drain(block=True)
                continue
            try:
                item = next(it)
            except StopIteration:
                break
            pending[pool.submit(fn, item)] = item
        while pending:
            drain(block=True)
    return sum(1 for _ in it)
