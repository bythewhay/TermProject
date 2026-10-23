from collections import Counter

import pytest

from transpile_study.shared.records import RunState
from transpile_study.shared.units import (
    next_step, plan_units, step_key, unit_done, unit_order,
)

OK_S1 = {"kind": "S1", "truncated": False, "extraction": "ok"}
TRUNCATED_S1 = {"kind": "S1", "truncated": True, "extraction": "ok"}
NO_CODE_S1 = {"kind": "S1", "truncated": False, "extraction": "no_code_block"}
ANN = {"status": "ok"}
TR = {"status": "ok"}
B = {"kind": "B"}

TABLES = {"call": "calls", "annotate": "annotations", "transpile": "transpiles"}


def state(unit=("t1", "S1", "baseline"), run=1, **records):
    tables = {"calls": {}, "annotations": {}, "transpiles": {}, "evals": {}}
    for step, record in records.items():
        tables[TABLES[step.split(":")[0]]][step_key(unit, step, run)] = record
    return RunState(**tables)


def test_plan_units_counts():
    units = plan_units(["t1", "t2"], ["baseline", "thinking"])
    assert Counter(u[1] for u in units) == {"C0": 4, "S1": 4, "BO": 4, "AO": 2}


def test_unit_order_is_fixed_per_run():
    units = plan_units(["t1", "t2", "t3"], ["baseline"])
    assert unit_order(units, 680, 1) == unit_order(units, 680, 1) != unit_order(units, 680, 2)
    assert sorted(unit_order(units, 680, 1)) == sorted(units)


@pytest.mark.parametrize("recorded, expected", [
    ({}, "call:S1"),
    ({"call:S1": OK_S1}, "annotate:S1"),
    ({"call:S1": OK_S1, "annotate:S1": ANN}, "transpile:S1"),
    ({"call:S1": OK_S1, "annotate:S1": ANN, "transpile:S1": TR}, "call:B"),
    ({"call:S1": OK_S1, "annotate:S1": ANN, "transpile:S1": TR, "call:B": B}, None),
    ({"call:S1": TRUNCATED_S1}, None),
    ({"call:S1": NO_CODE_S1}, None),
])
def test_next_step_resumes_mid_unit(recorded, expected):
    assert next_step(("t1", "S1", "baseline"), state(**recorded), 1) == expected
    assert unit_done(("t1", "S1", "baseline"), state(**recorded), 1) == (expected is None)


def test_reference_annotation_is_shared_by_both_oracle_units():
    s = state(**{"annotate:reference": ANN})
    assert next_step(("t1", "AO", None), s, 1) == "transpile:reference"
    assert next_step(("t1", "BO", "baseline"), s, 1) == "call:BO"
    assert next_step(("t1", "BO", "thinking"), s, 1) == "call:BO"
    assert next_step(("t2", "BO", "baseline"), s, 1) == "annotate:reference"


def test_step_keys():
    assert step_key(("t1", "S1", "baseline"), "call:B", 2) == ("t1", "B", "baseline", 2)
    assert step_key(("t1", "BO", "baseline"), "annotate:reference", 2) == ("t1", "reference", None, 2)
