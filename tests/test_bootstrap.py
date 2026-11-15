import csv
import dataclasses
import json
import math
import shutil
from collections import Counter
from pathlib import Path

import pytest
import yaml
from test_analysis import TASKS, ev, tmp_run, write  # noqa: F401  (tmp_run is a fixture)

from transpile_study.analysis.components.attempts import Attempt
from transpile_study.analysis.components.bootstrap import paired_bootstrap
from transpile_study.analysis.components.metrics import pass_at_1
from transpile_study.analysis.components.tables import rq3_table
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


def analysis_config(run_dir, tmp_path, configurations=("baseline", "thinking")):
    """A config for the tmp_run fixture, whose records are renamed to the configured baseline."""
    tasks_file = tmp_path / "tasks.jsonl"
    rows = [{"task_id": t, "source": s.source, "entry_point": "f", "cpp_prompt": "", "cpp_signature": "",
             "cpp_tests": "", "python_prompt": "", "reference_python": None, "python_tests": "", "cpp_name": "f"}
            for t, s in TASKS.items()]
    tasks_file.write_text("".join(json.dumps(r) + "\n" for r in rows))
    config = tmp_path / "experiment.yaml"
    config.write_text(yaml.safe_dump({
        "configurations": {c: {} for c in configurations},
        "analysis": {"bootstrap": 30, "seed": 1, "caps": [64]},
        "dataset": {"tasks_file": str(tasks_file), "harness_validation_file": str(tmp_path / "missing.csv")},
    }))
    for name in ("calls", "annotations", "transpiles", "evals"):
        f = run_dir / f"{name}.jsonl"
        f.write_text(f.read_text().replace('"c1"', '"baseline"'))
    return str(config)


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


@pytest.fixture
def analysed(tmp_run, tmp_path):  # noqa: F811
    out = tmp_path / "out"
    write_analysis(analysis_config(tmp_run, tmp_path), [tmp_run], out)
    return out


def test_write_analysis_smoke(analysed):
    summary = (analysed / "summary.md").read_text()
    assert "tokens per correct" in summary
    assert "RQ1" in summary and "A_oracle determinism" in summary
    assert (analysed / "performance.csv").exists() and (analysed / "rq2.csv").exists()


def test_comparisons_report_each_subset_with_solved_counts_and_generated_tokens(analysed):
    rows = [r for r in read_csv(analysed / "rq2.csv") if r["comparison"] == "baseline: A vs C0"]
    assert {r["subset"] for r in rows} == {"humaneval", "mbpp", "combined"}
    pick_ = {(r["subset"], r["metric"]): r for r in rows}
    he = pick_["humaneval", "tokens per correct"]       # t1: A passes with 250 tokens, C0 with 160
    assert (float(he["x value"]), float(he["y value"]), he["tasks"]) == (250.0, 160.0, "1")
    assert (he["x solved per run"], he["y solved per run"]) == ("1", "1")
    assert pick_["mbpp", "pass@1"]["x solved per run"] == "0"      # t2 fails in both
    assert float(pick_["humaneval", "generated tokens per correct"]["x value"]) == 50.0   # 30 + 20, no input
    assert pick_["combined", "pass@1"]["x solved per run"] == "1"


def test_rq1_has_generated_tokens_per_call_and_caps_have_solved_counts(analysed):
    rq1 = {(r["subset"], r["metric"]): r for r in read_csv(analysed / "rq1.csv") if r["comparison"].startswith("baseline")}
    assert float(rq1["combined", "tokens per call"]["y value"]) == 250.0          # S1: 200 + 30 + 20
    assert float(rq1["combined", "generated tokens per call"]["y value"]) == 50.0
    caps = read_csv(analysed / "caps.csv")
    assert {"solved per run", "tokens per correct (generated)"} <= set(caps[0])


def test_rq3_has_one_sanity_line_for_the_configuration_independent_a_oracle(analysed):
    rows = read_csv(analysed / "rq3.csv")
    oracle = [r for r in rows if r["comparison"].startswith("A_oracle")]
    assert [(r["comparison"], r["subset"], r["metric"]) for r in oracle] == [
        ("A_oracle: configuration-independent", "combined", "pass@1")]
    (line,) = oracle
    assert (line["x"], float(line["x value"]), float(line["difference (x - y)"])) == ("baseline, thinking", 1.0, 0.0)
    assert line["tasks"] == "2" and line["x solved per run"] == "2"
    assert {r["comparison"] for r in rows} >= {"C0: thinking vs baseline", "B_oracle: thinking vs baseline"}


def test_rq2_compares_b_with_a(analysed):
    rows = [r for r in read_csv(analysed / "rq2.csv") if r["comparison"] == "baseline: B vs A"]
    assert {(r["subset"], r["x"], r["y"]) for r in rows if r["metric"] == "pass@1"} == {
        (s, "baseline/B", "baseline/A") for s in ("humaneval", "mbpp", "combined")}


def test_rq3_compares_the_non_baseline_configurations_with_each_other():
    # C0 passes 1 of 3 runs on every task at baseline, 2 with few-shot and 3 with thinking
    attempts = [dataclasses.replace(a, config=config)
                for config, k in (("baseline", 1), ("few-shot", 2), ("thinking", 3))
                for a in side({f"t{i}": k for i in range(10)}, "C0")]
    cfg = {"configurations": {"baseline": {}, "few-shot": {}, "thinking": {}}, "analysis": {"bootstrap": 30, "seed": 1}}
    header, *body = rq3_table(attempts, cfg)
    rows = [dict(zip(header, r)) for r in body]
    assert {r["comparison"] for r in rows if r["comparison"].startswith("C0:")} == {"C0: few-shot vs baseline", "C0: thinking vs baseline",
                                                                                    "C0: thinking vs few-shot"}
    (line,) = [r for r in rows if r["comparison"] == "C0: thinking vs few-shot" and r["subset"] == "combined"
               and r["metric"] == "pass@1"]
    assert (line["x"], line["y"]) == ("thinking/C0", "few-shot/C0")
    assert line["difference (x - y)"] == pytest.approx(1 / 3)


def test_tokens_by_stage_splits_b_into_its_two_calls(analysed):
    rows = {(r["condition"], r["call"]): r for r in read_csv(analysed / "tokens_by_stage.csv") if r["configuration"] == "baseline"}
    assert set(rows) == {("C0", "C0"), ("A", "S1"), ("B", "S1"), ("B", "B"), ("B_oracle", "BO")}
    b = rows["B", "B"]
    assert (b["calls"], b["input total"], b["reasoning total"], b["output total"]) == ("2", "600", "20", "80")
    assert b["output median per task"] == "40.0"
    assert rows["B", "S1"]["input total"] == "400"


def test_csv_values_are_raw_and_markdown_rounded_and_compile_is_charged(analysed):
    perf = [r for r in read_csv(analysed / "time_by_stage.csv") if r["condition"] == "B"][0]
    assert perf["prefill total s"] == "2.2"
    summary = (analysed / "summary.md").read_text()
    assert "Test seconds are measured but not charged" in summary
    assert "Compile and test" not in summary


def test_csv_keeps_full_precision(tmp_path):
    from transpile_study.analysis.report import _cell
    assert _cell(1 / 3) == repr(1 / 3) and _cell(1 / 3, True) == "0.3333"


def test_a_complete_run_has_no_incomplete_block(tmp_run, tmp_path):  # noqa: F811
    out = tmp_path / "out"
    write_analysis(analysis_config(tmp_run, tmp_path, ["baseline"]), [tmp_run], out)
    assert "INCOMPLETE" not in (out / "summary.md").read_text()
    assert read_csv(out / "completeness.csv") == [
        {"path": str(tmp_run), "run": "1", "tasks": "2", "units planned": "8", "units not done": "0",
         "evaluations pending": "0"}]


def drop(path, name, predicate):
    lines = (path / name).read_text().splitlines(keepends=True)
    (path / name).write_text("".join(ln for ln in lines if not predicate(json.loads(ln))))


def test_missing_units_and_evaluations_put_an_incomplete_block_at_the_top(tmp_run, tmp_path, capsys):  # noqa: F811
    config = analysis_config(tmp_run, tmp_path, ["baseline"])
    drop(tmp_run, "calls.jsonl", lambda r: (r["task_id"], r["kind"]) == ("t2", "B"))
    drop(tmp_run, "evals.jsonl", lambda r: (r["task_id"], r["condition"]) == ("t1", "C0"))
    out = tmp_path / "out"
    write_analysis(config, [tmp_run], out)
    lines = (out / "summary.md").read_text().splitlines()
    assert lines[0] == "# Analysis summary" and lines[2].startswith("**INCOMPLETE:")
    assert f"{tmp_run}: 1 of 8 generation units not done, 1 evaluations pending" in lines[3]
    assert read_csv(out / "completeness.csv")[0]["units not done"] == "1"
    assert "INCOMPLETE" in capsys.readouterr().out


def test_completeness_counts_only_the_runs_sample(tmp_run, tmp_path):  # noqa: F811
    config = analysis_config(tmp_run, tmp_path, ["baseline", "thinking"])   # no thinking records at all
    (tmp_path / "sample.json").write_text(json.dumps({"task_ids": ["t1"]}))
    out = tmp_path / "out"
    write_analysis(config, [tmp_run], out, str(tmp_path / "sample.json"))
    row = read_csv(out / "completeness.csv")[0]
    assert (row["tasks"], row["units planned"], row["units not done"]) == ("1", "7", "3")


def test_a_run_number_in_two_paths_is_an_error(tmp_run, tmp_path):  # noqa: F811
    config = analysis_config(tmp_run, tmp_path)
    copy = tmp_path / "other" / "run-1"
    shutil.copytree(tmp_run, copy)
    with pytest.raises(ValueError, match="run 1 appears in more than one --path"):
        write_analysis(config, [tmp_run, copy], tmp_path / "out")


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


def test_spread_columns_stay_unrounded_in_the_csv_and_rounded_in_markdown(tmp_path):
    from dataclasses import replace

    from transpile_study.analysis.components.tables import performance_table
    from transpile_study.analysis.report import markdown_table, write_csv
    a = attempt("t1", 1, True)
    a = replace(a, seconds={**a.seconds, "prefill": 10234.5})
    table = performance_table([a], ["c1"])
    write_csv(tmp_path / "p.csv", table)
    row = [r for r in read_csv(tmp_path / "p.csv") if r["subset"] == "combined"][0]
    assert row["seconds per correct"] == "10234.5"
    assert row["seconds per correct, per run"] == "10234.5"
    assert row["seconds per correct, range"] == "10234.5;10234.5"
    markdown = markdown_table(table)
    assert "1.023e+04 to 1.023e+04" in markdown and "10234.5" not in markdown


def test_study_analyze_passes_sample_and_limit_on(monkeypatch, tmp_path):
    import sys

    from transpile_study import cli
    from transpile_study.analysis import report
    seen = []
    monkeypatch.setattr(report, "write_analysis", lambda *a, **k: seen.append((a, k)))
    monkeypatch.setattr(sys, "argv", ["study", "analyze", "--path", "runs/p/run-1", "--out", "r", "--sample", "s.json",
                                      "--limit", "3"])
    cli.main()
    assert seen == [(("configs/experiment.yaml", [Path("runs/p/run-1")], Path("r"), "s.json", 3), {"header_fix": False})]


def test_study_analyze_passes_header_fix_on(monkeypatch):
    import sys

    from transpile_study import cli
    from transpile_study.analysis import report
    seen = []
    monkeypatch.setattr(report, "write_analysis", lambda *a, **k: seen.append(k))
    monkeypatch.setattr(sys, "argv", ["study", "analyze", "--path", "runs/p/run-1", "--out", "r", "--header-fix"])
    cli.main()
    assert seen == [{"header_fix": True}]


def test_task_issues_combine_the_harness_check_and_the_reference_check(tmp_path):
    from transpile_study.analysis.components.tables import task_issues
    harness, reference = tmp_path / "harness_validation.csv", tmp_path / "reference_check.csv"
    with open(harness, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["task_id", "stub_outcome", "stub_error", "contradictory_asserts", "humaneval_x_outcome", "humaneval_x_detail",
                    "humaneval_x_corrected_outcome"])
        w.writerows([["ok", "pass", "", "", "pass", "", ""], ["union", "compile_error", "error: Union_a", "", "", "", ""],
                     ["both", "pass", "", "3, 4", "", "", ""],
                     ["hx_fixed", "pass", "", "", "compile_error", "adapter:tuple", "pass"],     # the correction passes
                     ["hx_rejected", "pass", "", "", "failed_test", "assert", ""]])
    with open(reference, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["task_id", "reference_outcome", "reason", "reference_corrected_outcome"])
        w.writerows([["ok", "pass", "", ""], ["union", "pass", "", ""],
                     ["both", "fail", "reference fails its Python tests (exit_1)", ""],
                     ["fixed", "fail", "reference fails its Python tests (exit_1)", "pass"]])   # the runs use the correction
    assert task_issues(harness, reference) == {
        "ok": "", "union": "stub does not compile",
        "both": "asserts contradict each other, reference fails its Python tests", "fixed": "",
        "hx_fixed": "", "hx_rejected": "HumanEval-X solution rejected"}
    assert task_issues(None, reference)["both"] == "reference fails its Python tests"
    old_format = tmp_path / "old_reference_check.csv"   # written before the corrected column existed
    with open(old_format, "w", newline="") as f:
        csv.writer(f).writerows([["task_id", "reference_outcome", "reason"], ["both", "fail", "exit_1"]])
    assert task_issues(None, old_format) == {"both": "reference fails its Python tests"}
    old_harness = tmp_path / "old_harness_validation.csv"   # written before the corrected column existed
    with open(old_harness, "w", newline="") as f:
        csv.writer(f).writerows([["task_id", "stub_outcome", "stub_error", "contradictory_asserts", "humaneval_x_outcome",
                                  "humaneval_x_detail"], ["hx", "pass", "", "", "failed_test", "assert"]])
    assert task_issues(old_harness, None) == {"hx": "HumanEval-X solution rejected"}
    assert task_issues(tmp_path / "missing.csv", None) is None


def test_performance_table_gives_the_tokens_of_a_correct_attempt():
    from dataclasses import replace

    from transpile_study.analysis.components.tables import performance_table
    rows = [replace(attempt("t1", 1, True), tokens={"input": 10, "reasoning": 0, "output": 30}),
            replace(attempt("t2", 1, False), tokens={"input": 900, "reasoning": 0, "output": 0})]
    header, *body = performance_table(rows, ["c1"])
    (row,) = [dict(zip(header, r)) for r in body if r[2] == "combined"]
    assert row["tokens per correct (total)"] == 940.0          # all cost over solved
    assert row["tokens of a correct attempt (total)"] == 40.0  # the solved attempt alone
