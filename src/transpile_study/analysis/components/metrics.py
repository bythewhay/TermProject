"""The study's metrics over lists of Attempts."""
from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable, Sequence
from statistics import fmean

from .attempts import CHARGED, Attempt


def total_tokens(a: Attempt) -> int:
    return sum(a.tokens.values())


def generated_tokens(a: Attempt) -> int:
    return a.tokens["reasoning"] + a.tokens["output"]


def charged_seconds(a: Attempt) -> float:
    return sum(a.seconds[k] for k in CHARGED)


def _by_run(attempts: Sequence[Attempt]) -> dict[int, list[Attempt]]:
    runs: dict[int, list[Attempt]] = defaultdict(list)
    for a in attempts:
        runs[a.run].append(a)
    return dict(sorted(runs.items()))


def per_correct(attempts: Sequence[Attempt], cost: Callable[[Attempt], float]) -> dict[int, tuple[float | None, int]]:
    """Per run: (cost of all attempts / solved attempts, solved); None when nothing was solved."""
    out: dict[int, tuple[float | None, int]] = {}
    for run, rows in _by_run(attempts).items():
        solved = sum(a.passed for a in rows)
        out[run] = (sum(cost(a) for a in rows) / solved if solved else None, solved)
    return out


def mean_of_solved(attempts: Sequence[Attempt], cost: Callable[[Attempt], float]) -> dict[int, float | None]:
    """Per run: the mean cost of a solved attempt, failures left out; None when nothing was solved."""
    out: dict[int, float | None] = {}
    for run, rows in _by_run(attempts).items():
        solved = [cost(a) for a in rows if a.passed]
        out[run] = fmean(solved) if solved else None
    return out


def pass_at_1(attempts: Sequence[Attempt]) -> float:
    runs = _by_run(attempts)
    return fmean(sum(a.passed for a in rows) / len(rows) for rows in runs.values()) if runs else 0.0


def truncation_rate(attempts: Sequence[Attempt]) -> float:
    calls = sum(a.calls for a in attempts)
    return sum(a.truncated_calls for a in attempts) / calls if calls else 0.0


def outcome_breakdown(attempts: Sequence[Attempt], s1_passed: dict[tuple[str, str, int], bool]
                      ) -> dict[tuple[bool, bool], tuple[int, int]]:
    """(stage-1 Python ok, C++ ok) -> (attempts, tokens). `s1_passed` should come from s1_python_passed,
    which only has stage 1s that produced Python; one absent from it counts as not ok."""
    out: dict[tuple[bool, bool], tuple[int, int]] = {}
    for a in attempts:
        key = (s1_passed.get((a.task_id, a.config, a.run), False), a.passed)
        count, tokens = out.get(key, (0, 0))
        out[key] = (count + 1, tokens + total_tokens(a))
    return out


def silent_repair_rate(b_attempts: Sequence[Attempt], s1_passed: dict[tuple[str, str, int], bool]
                       ) -> tuple[float | None, int]:
    """Share of B attempts that pass, among those whose stage-1 Python ran and failed; and how many those are.
    `s1_passed` should come from s1_python_passed; a stage 1 absent from it produced no Python and is skipped."""
    rows = [a for a in b_attempts if s1_passed.get((a.task_id, a.config, a.run)) is False]
    return (sum(a.passed for a in rows) / len(rows) if rows else None), len(rows)
