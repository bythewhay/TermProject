"""Paired bootstrap over tasks: a draw resamples tasks, and takes all of a drawn task's runs with it."""
from __future__ import annotations

import math
import random
from collections import defaultdict
from collections.abc import Callable, Sequence
from typing import NamedTuple

from .attempts import Attempt


class Bootstrap(NamedTuple):
    diff: float
    lo: float
    hi: float
    skipped: int        # draws whose statistic was undefined on either side
    x_value: float      # the statistic on the original common tasks, each side
    y_value: float
    n_tasks: int        # tasks common to both sides


def _percentile(sorted_values: list[float], q: float) -> float:
    pos = q * (len(sorted_values) - 1)
    lo, hi = math.floor(pos), math.ceil(pos)
    return sorted_values[lo] + (sorted_values[hi] - sorted_values[lo]) * (pos - lo)


def _undefined(value: float | None) -> bool:
    return value is None or math.isnan(value)


def bootstrap(x: Sequence[Attempt], y: Sequence[Attempt], statistic: Callable[[Sequence[Attempt]], float],
              n_boot: int, seed: int) -> Bootstrap:
    """Resample the task ids common to `x` and `y` with replacement; each draw takes every attempt of the
    drawn task from both sides. A statistic returns NaN (or None) where it is undefined, e.g. nothing solved;
    such draws are skipped and counted."""
    by_task: dict[str, tuple[list[Attempt], list[Attempt]]] = defaultdict(lambda: ([], []))
    for side, rows in enumerate((x, y)):
        for a in rows:
            by_task[a.task_id][side].append(a)
    common = sorted(t for t, (xs, ys) in by_task.items() if xs and ys)
    if not common:
        nan = float("nan")
        return Bootstrap(nan, nan, nan, 0, nan, nan, 0)
    xv, yv = (statistic([a for t in common for a in by_task[t][side]]) for side in (0, 1))
    diff = float("nan") if _undefined(xv) or _undefined(yv) else xv - yv
    rng = random.Random(seed)
    diffs: list[float] = []
    for _ in range(n_boot):
        drawn = rng.choices(common, k=len(common))
        dx = statistic([a for t in drawn for a in by_task[t][0]])
        dy = statistic([a for t in drawn for a in by_task[t][1]])
        if _undefined(dx) or _undefined(dy):
            continue
        diffs.append(dx - dy)
    skipped = n_boot - len(diffs)
    if not diffs:
        return Bootstrap(diff, float("nan"), float("nan"), skipped, xv, yv, len(common))
    diffs.sort()
    return Bootstrap(diff, _percentile(diffs, 0.025), _percentile(diffs, 0.975), skipped, xv, yv, len(common))


def paired_bootstrap(x: Sequence[Attempt], y: Sequence[Attempt], statistic: Callable[[Sequence[Attempt]], float],
                     n_boot: int, seed: int) -> tuple[float, float, float]:
    """(statistic(x) - statistic(y), lower, upper) with 95% percentile bounds."""
    b = bootstrap(x, y, statistic, n_boot, seed)
    return b.diff, b.lo, b.hi
