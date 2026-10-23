"""Generation units: one pipeline each, resumable step by step from the run's records."""
from __future__ import annotations

import random
from collections.abc import Sequence

from .records import RunState, needs_b

Unit = tuple[str, str, str | None]   # (task_id, kind, config); config None for the A oracle
UNIT_KINDS = ("C0", "S1", "BO", "AO")
STEPS = {
    "C0": ("call:C0",),
    "S1": ("call:S1", "annotate:S1", "transpile:S1", "call:B"),
    "BO": ("annotate:reference", "call:BO"),
    "AO": ("annotate:reference", "transpile:reference"),
}

# Which RunState dict holds the records of each step prefix.
STEP_TABLES = {"call": "calls", "annotate": "annotations", "transpile": "transpiles"}


def plan_units(task_ids: Sequence[str], configs: Sequence[str]) -> list[Unit]:
    units: list[Unit] = []
    for task in task_ids:
        for config in configs:
            units += [(task, "C0", config), (task, "S1", config), (task, "BO", config)]
        units.append((task, "AO", None))
    return units


def unit_order(units: list[Unit], seed: int, run: int) -> list[Unit]:
    shuffled = list(units)
    random.Random(f"{seed}|{run}").shuffle(shuffled)
    return shuffled


def step_table(state: RunState, step: str) -> dict[tuple, dict]:
    """The RunState dict that records `step` (calls, annotations or transpiles)."""
    return getattr(state, STEP_TABLES[step.split(":")[0]])


def step_key(unit: Unit, step: str, run: int) -> tuple:
    """The key, in step_table(state, step), of the record this step writes."""
    task, _, config = unit
    prefix, name = step.split(":")
    if name == "reference":
        return (task, "reference", None, run)
    return (task, name, config, run)


def next_step(unit: Unit, state: RunState, run: int) -> str | None:
    for step in STEPS[unit[1]]:
        if step_key(unit, step, run) in step_table(state, step):
            if step == "call:S1" and not needs_b(step_table(state, step)[step_key(unit, step, run)]):
                return None   # truncated or no code: nothing to annotate, transpile or ask B about
            continue
        return step
    return None


def unit_done(unit: Unit, state: RunState, run: int) -> bool:
    return next_step(unit, state, run) is None
