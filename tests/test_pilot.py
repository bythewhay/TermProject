import random
from types import SimpleNamespace

import pytest

from transpile_study.pilot.components.projection import (
    bootstrap_total,
    project_total,
)
from transpile_study.shared.caps import simulate_cap
from transpile_study.pilot.run import call_seed, run_queue, stratified_sample


def test_call_seed_is_stable_and_distinct_per_call():
    a = call_seed("HumanEval_0_x", "C0", "baseline", 1)
    assert a == call_seed("HumanEval_0_x", "C0", "baseline", 1)
    assert a != call_seed("HumanEval_0_x", "S1", "baseline", 1)
    assert a != call_seed("HumanEval_0_x", "C0", "baseline", 2)
    assert 0 <= a < 2**31


def test_stratified_sample_keeps_dataset_proportions():
    tasks = [SimpleNamespace(task_id=f"h{i}", source="humaneval") for i in range(10)]
    tasks += [SimpleNamespace(task_id=f"m{i}", source="mbpp") for i in range(30)]
    sample = stratified_sample(tasks, 8, seed=1)
    assert sum(t.source == "humaneval" for t in sample) == 2
    assert sum(t.source == "mbpp" for t in sample) == 6
    assert [t.task_id for t in sample] == [t.task_id for t in stratified_sample(tasks, 8, seed=1)]


def test_run_queue_schedules_translation_after_its_stage1_and_only_on_success():
    executed = []

    def execute(call):
        executed.append(call)
        # Stage 1 for task "bad" produces no extractable Python, so its B call never runs.
        return {"extraction": "ok" if call[0] != "bad" else "no_code_block"}

    queue = [(task, kind, "baseline") for task in ("good", "bad") for kind in ("C0", "S1", "BO")]
    run_queue(queue, execute, random.Random(0))

    assert ("good", "B", "baseline") in executed
    assert executed.index(("good", "B", "baseline")) > executed.index(("good", "S1", "baseline"))
    assert ("bad", "B", "baseline") not in executed
    assert len(executed) == 7


def test_project_total_scales_stratum_means_by_stratum_size():
    rows = [("he", 10.0), ("he", 20.0), ("mb", 1.0), ("mb", 3.0)]
    assert project_total(rows, {"he": 100, "mb": 10}) == pytest.approx(1520.0)


def test_project_total_requires_every_stratum_in_the_sample():
    with pytest.raises(ValueError):
        project_total([("he", 1.0)], {"he": 10, "mb": 10})


def test_bootstrap_interval_collapses_when_tasks_are_identical():
    rows = [("he", 5.0)] * 4 + [("mb", 2.0)] * 4
    assert bootstrap_total(rows, {"he": 10, "mb": 20}, n_boot=200, seed=0) == pytest.approx((90.0, 90.0))


def test_bootstrap_interval_brackets_the_point_estimate():
    rows = [("he", float(v)) for v in (1, 5, 9, 30)] + [("mb", float(v)) for v in (2, 2, 8, 1)]
    sizes = {"he": 50, "mb": 100}
    lo, hi = bootstrap_total(rows, sizes, n_boot=500, seed=0)
    assert lo < project_total(rows, sizes) < hi


def test_simulate_cap_truncates_long_calls_at_their_decode_rate():
    call = {"completion_tokens": 1000, "prompt_ms": 100.0, "predicted_ms": 10000.0}
    assert simulate_cap(call, 400) == pytest.approx((4.1, True))


def test_simulate_cap_leaves_short_calls_alone():
    call = {"completion_tokens": 300, "prompt_ms": 100.0, "predicted_ms": 3000.0}
    assert simulate_cap(call, 400) == pytest.approx((3.1, False))


def test_per_task_seconds_sums_every_call_of_a_task_within_the_chosen_configurations():
    from transpile_study.pilot.components.report import per_task_seconds

    calls = [
        {"task_id": "a", "source": "he", "config": "baseline", "wall_s": 1.0},
        {"task_id": "a", "source": "he", "config": "baseline", "wall_s": 2.0},
        {"task_id": "a", "source": "he", "config": "thinking", "wall_s": 10.0},
        {"task_id": "b", "source": "mb", "config": "baseline", "wall_s": 3.0},
    ]
    assert per_task_seconds(calls, ["baseline"]) == [("he", 3.0), ("mb", 3.0)]
    assert per_task_seconds(calls, ["baseline", "thinking"]) == [("he", 13.0), ("mb", 3.0)]
