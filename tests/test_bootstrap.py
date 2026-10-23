import json
import math
from collections import Counter

import pytest
import yaml
from test_analysis import TASKS, ev, tmp_run, write  # noqa: F401  (tmp_run is a fixture)

from transpile_study.analysis.components.attempts import Attempt
from transpile_study.analysis.components.bootstrap import paired_bootstrap
from transpile_study.analysis.components.metrics import pass_at_1
from transpile_study.analysis.report import write_analysis


def attempt(task, run, passed, condition="C0"):
    return Attempt(task, "humaneval", condition, "c1", run, passed, None if passed else "failed_test",
                   {"input": 0, "reasoning": 0, "output": 0},
                   dict.fromkeys(("prefill", "decode", "annotation", "transpile", "compile", "test"), 0.0),
                   None, 1, 0)


def side(pass_rate_by_task, condition):
    return [attempt(t, r, r <= k, condition) for t, k in pass_rate_by_task.items() for r in (1, 2, 3)]


def test_identical_sides_give_a_zero_interval():
    xs = side({f"t{i}": i % 4 for i in range(20)}, "C0")
    assert paired_bootstrap(xs, xs, pass_at_1, 500, 0) == (0.0, 0.0, 0.0)


def test_a_clear_difference_excludes_zero():
    # x passes 2 of 3 runs on every task, y none; the sides differ on every task
    xs = side({f"t{i}": 2 for i in range(30)}, "A")
    ys = side({f"t{i}": 0 for i in range(30)}, "C0")
    diff, lo, hi = paired_bootstrap(xs, ys, pass_at_1, 500, 0)
    assert diff == pytest.approx(2 / 3)
    assert 0 < lo <= diff <= hi


def test_draws_keep_all_runs_of_a_task_together():
    xs = side({f"t{i}": 1 for i in range(8)}, "A")
    ys = side({f"t{i}": 2 for i in range(8)}, "C0")
    seen = []

    def statistic(rows):
        counts = Counter(a.task_id for a in rows)
        for task_id, n in counts.items():   # a task drawn k times has k * 3 attempts, each run k times
            assert n % 3 == 0
            assert {r: c for r, c in Counter(a.run for a in rows if a.task_id == task_id).items()} == \
                dict.fromkeys((1, 2, 3), n // 3)
        seen.append(len(rows))
        return pass_at_1(rows)

    paired_bootstrap(xs, ys, statistic, 50, 1)
    assert set(seen) == {24}   # every draw has as many tasks as the original, three runs each


def test_draws_without_solves_are_skipped_not_fatal():
    xs = side({"t0": 3, "t1": 0}, "A")
    ys = side({"t0": 0, "t1": 0}, "C0")
    def per_solved(rows):
        solved = sum(a.passed for a in rows)
        return len(rows) / solved if solved else float("nan")
    diff, lo, hi = paired_bootstrap(xs, ys, per_solved, 100, 0)   # y never solves: every draw is skipped
    assert all(math.isnan(v) for v in (diff, lo, hi))


def test_write_analysis_smoke(tmp_run, tmp_path):  # noqa: F811
    tasks_file = tmp_path / "tasks.jsonl"
    rows = [{"task_id": t, "source": s.source, "entry_point": "f", "cpp_prompt": "", "cpp_signature": "",
             "cpp_tests": "", "python_prompt": "", "reference_python": None, "python_tests": "", "cpp_name": "f"}
            for t, s in TASKS.items()]
    tasks_file.write_text("".join(json.dumps(r) + "\n" for r in rows))
    config = tmp_path / "experiment.yaml"
    config.write_text(yaml.safe_dump({
        "configurations": {"baseline": {}, "thinking": {}},
        "analysis": {"bootstrap": 30, "seed": 1, "caps": [64]},
        "dataset": {"tasks_file": str(tasks_file), "harness_validation_file": str(tmp_path / "missing.csv")},
    }))
    # the fixture's records use configuration "c1"; rename it to the configured baseline
    for name in ("calls", "annotations", "transpiles", "evals"):
        f = tmp_run / f"{name}.jsonl"
        f.write_text(f.read_text().replace('"c1"', '"baseline"'))
    out = tmp_path / "out"
    write_analysis(str(config), [tmp_run], out)
    summary = (out / "summary.md").read_text()
    assert "tokens per correct" in summary
    assert "RQ1" in summary and "A_oracle determinism" in summary
    assert (out / "performance.csv").exists() and (out / "rq2.csv").exists()


def test_determinism_lists_tasks_whose_oracle_differs_across_runs(tmp_path):
    from transpile_study.analysis.components.record_tables import determinism_table
    for run, code, outcome in ((1, "int f();", "pass"), (2, "int g();", "pass")):
        path = tmp_path / f"run-{run}"
        ann = {"task_id": "t1", "input": "reference", "config": None, "run": run, "status": "annotated", "code": "x"}
        tr = {**ann, "code": code, "status": "ok"}
        write(path, "annotations.jsonl", [ann])
        write(path, "transpiles.jsonl", [tr])
        write(path, "evals.jsonl", [ev("t1", "A_oracle", outcome, config=None, run=run)])
    rows = determinism_table([tmp_path / "run-1", tmp_path / "run-2"])
    assert rows[1:] == [["annotated code", 1, 0, ""], ["py2many output", 1, 1, "t1"], ["outcome", 1, 0, ""]]
