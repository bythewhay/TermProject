"""Scale pilot measurements up to the full task set (stratified by dataset) with a bootstrap range."""

import random
from collections import defaultdict
from statistics import fmean

from transpile_study.shared.caps import simulate_cap  # noqa: F401  (re-exported for the pilot)


def _by_stratum(rows: list[tuple[str, float]]) -> dict[str, list[float]]:
    groups: dict[str, list[float]] = defaultdict(list)
    for stratum, value in rows:
        groups[stratum].append(value)
    return groups


def _total(groups: dict[str, list[float]], sizes: dict[str, int]) -> float:
    missing = [s for s in sizes if not groups.get(s)]
    if missing:
        raise ValueError(f"no sampled tasks for strata: {missing}")
    return sum(n * fmean(groups[s]) for s, n in sizes.items())


def project_total(rows: list[tuple[str, float]], sizes: dict[str, int]) -> float:
    """Sum over strata of (tasks in the full set) x (mean per sampled task)."""
    return _total(_by_stratum(rows), sizes)


def bootstrap_total(rows: list[tuple[str, float]], sizes: dict[str, int], n_boot: int = 2000, seed: int = 0,
                    level: float = 0.95) -> tuple[float, float]:
    """Percentile interval for project_total, resampling tasks within each stratum."""
    groups = _by_stratum(rows)
    rng = random.Random(seed)
    totals = sorted(
        _total({s: rng.choices(v, k=len(v)) for s, v in groups.items()}, sizes) for _ in range(n_boot)
    )
    tail = (1 - level) / 2
    return totals[int(tail * (n_boot - 1))], totals[round((1 - tail) * (n_boot - 1))]
