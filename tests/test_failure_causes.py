import csv

import pytest
import yaml
from test_analysis import TASKS, ev, tmp_run, write  # noqa: F401  (tmp_run is a fixture)
from test_bootstrap import analysis_config

from transpile_study.analysis.classify import classify_failures
from transpile_study.analysis.components.failure_causes import attempt_cause, compile_cause


@pytest.mark.parametrize("log, cause", [
    ("main.cpp:3:1: error: 'Union_std_string_long' does not name a type", "union_type_undefined"),
    ("main.cpp:3:37: error: 'Union_long_std_vector_long_' was not declared in this scope", "union_type_undefined"),
    ("main.cpp:40:30: error: no match for 'operator==' (operand types are 'Union_std_string_long' and 'const char [5]')", "union_type_mismatch"),
    ("main.cpp:3:30: error: type/value mismatch at argument 1 in template parameter list for 'template<...> class std::map' ... std::nullopt", "invalid_type"),
    ("main.cpp:3:45: error: two or more data types in declaration of 'parameter'", "keyword_parameter"),
    ("main.cpp:9:22: error: inconsistent user-defined literal suffixes 'Python' and 'PHP' in string literal", "broken_test_literal"),
    ("main.cpp:5:1: error: expected ';' before '}' token", "other_compile_error"),
])
def test_compile_cause(log, cause):
    assert compile_cause(log) == cause


def test_attempt_cause_groups_non_compile_outcomes():
    assert attempt_cause({"outcome": "pass"}) == "pass"
    assert attempt_cause({"outcome": "failed_test"}) == "runtime_failure"
    assert attempt_cause({"outcome": "timeout"}) == "runtime_failure"
    assert attempt_cause({"outcome": "transpiler_rejection"}) == "early_failure"
    assert attempt_cause({"outcome": "compile_error", "log": "error: 'Union_a_b' does not name a type"}) == "union_type_undefined"


def test_classify_failures_reports_with_and_without_the_defect_tasks(tmp_run, tmp_path):  # noqa: F811
    config = analysis_config(tmp_run, tmp_path)
    cfg = yaml.safe_load(open(config))
    validation = tmp_path / "harness_validation.csv"
    with open(validation, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["task_id", "stub_outcome", "stub_error", "humaneval_x_outcome", "humaneval_x_detail"])
        w.writerow(["t1", "pass", "", "pass", ""])
        w.writerow(["t2", "compile_error", "main.cpp:3:1: error: 'Union_std_string_long' does not name a type", "pass", ""])
    cfg["dataset"]["harness_validation_file"] = str(validation)
    yaml.safe_dump(cfg, open(config, "w"))
    evals = tmp_run / "evals.jsonl"
    evals.write_text(evals.read_text().replace(
        '"task_id": "t2", "condition": "C0", "config": "baseline", "run": 1, "outcome": "compile_error"',
        '"task_id": "t2", "condition": "C0", "config": "baseline", "run": 1, "outcome": "compile_error", '
        '"log": "x.cpp:1: error: no match for \'operator==\' (operand types are \'Union_a_b\')"'))

    out = tmp_path / "out"
    classify_failures(config, [tmp_run], out)
    md = (out / "untestable.md").read_text()
    print(md)
    assert "union_type_undefined" in md and "union_type_mismatch" in md
    assert "pass@1, all tasks" in md and "pass@1, without defects" in md
    rows = list(csv.DictReader(open(out / "untestable.csv")))
    assert {r["task"] for r in rows} == {"t2"}
    c0 = next(r for r in rows if r["condition"] == "C0" and r["configuration"] == "baseline")
    assert c0["union_type_mismatch"] == "1"
    oracle = [r for r in rows if r["condition"] == "A_oracle"]
    assert {r["configuration"] for r in oracle} == {"baseline", "thinking"}


def test_classify_failures_needs_the_harness_validation_file(tmp_run, tmp_path):  # noqa: F811
    with pytest.raises(SystemExit, match="study check-harness"):
        classify_failures(analysis_config(tmp_run, tmp_path), [tmp_run], tmp_path / "out")
