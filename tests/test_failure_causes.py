import csv

import pytest
import yaml
from test_analysis import TASKS, ev, tmp_run, write  # noqa: F401  (tmp_run is a fixture)
from test_bootstrap import analysis_config

from transpile_study.analysis.classify import _defect_row, _defect_tasks, classify_failures
from transpile_study.analysis.components.failure_causes import attempt_cause, compile_cause


@pytest.mark.parametrize("log, cause", [
    ("main.cpp:3:1: error: 'Union_std_string_long' does not name a type", "union_type_undefined"),
    ("main.cpp:3:37: error: 'Union_long_std_vector_long_' was not declared in this scope", "union_type_undefined"),
    ("main.cpp:40:30: error: no match for 'operator==' (operand types are 'Union_std_string_long' and 'const char [5]')", "union_type_mismatch"),
    ("main.cpp:3:30: error: type/value mismatch at argument 1 in template parameter list for 'template<...> class std::map' ... std::nullopt", "invalid_type"),
    ("main.cpp:3:45: error: two or more data types in declaration of 'parameter'", "keyword_parameter"),
    ("main.cpp:9:22: error: inconsistent user-defined literal suffixes 'Python' and 'PHP' in string literal", "broken_test_literal"),
    ("main.cpp:5:1: error: expected ';' before '}' token", "other_compile_error"),
    # g++ in a UTF-8 locale prints curly quotes
    ("main.cpp:3:1: error: \u2018Union_std_string_long\u2019 does not name a type", "union_type_undefined"),
    ("main.cpp:3:37: error: \u2018Union_long_std_vector_long_\u2019 was not declared in this scope", "union_type_undefined"),
    ("main.cpp:40:30: error: no match for \u2018operator==\u2019 (operand types are \u2018Union_std_string_long\u2019 and \u2018const char [5]\u2019)", "union_type_mismatch"),
    ("main.cpp:3:45: error: two or more data types in declaration of \u2018parameter\u2019", "keyword_parameter"),
    ("main.cpp:5:10: error: expected unqualified-id before \u2018char\u2019", "keyword_parameter"),
    ("main.cpp:5:10: error: expected unqualified-id before 'char'", "keyword_parameter"),
])
def test_compile_cause(log, cause):
    assert compile_cause(log) == cause


def test_attempt_cause_groups_non_compile_outcomes():
    assert attempt_cause({"outcome": "pass"}) == "pass"
    assert attempt_cause({"outcome": "failed_test"}) == "runtime_failure"
    assert attempt_cause({"outcome": "timeout"}) == "runtime_failure"
    assert attempt_cause({"outcome": "transpiler_rejection"}) == "early_failure"
    assert attempt_cause({"outcome": "compile_error", "log": "error: 'Union_a_b' does not name a type"}) == "union_type_undefined"


def _headline_rows(md):
    table = md.split("## Headline metrics")[1].split("\n\n", 2)[2].strip().splitlines()
    cells = [[c.strip() for c in line.strip("|").split("|")] for line in table]
    return {(r[0], r[1]): dict(zip(cells[0], r)) for r in cells[2:]}


def test_classify_failures_reports_with_and_without_the_defect_tasks(tmp_run, tmp_path):  # noqa: F811
    config = analysis_config(tmp_run, tmp_path)
    cfg = yaml.safe_load(open(config))
    validation = tmp_path / "harness_validation.csv"
    with open(validation, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["task_id", "stub_outcome", "stub_error", "contradictory_asserts", "humaneval_x_outcome", "humaneval_x_detail"])
        w.writerow(["t1", "pass", "", "", "pass", ""])
        w.writerow(["t2", "compile_error", "main.cpp:3:1: error: 'Union_std_string_long' does not name a type", "", "pass", ""])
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
    assert "covers 2 tasks, 'without defects' 1." in md
    headline = _headline_rows(md)
    # t1 passes C0 and t2 fails it: dropping the defect task leaves one task, solved
    c0 = headline["baseline", "C0"]
    assert (c0["tasks, all tasks"], c0["solved per run, all tasks"], c0["pass@1, all tasks"]) == ("2", "1", "0.5")
    assert (c0["tasks, without defects"], c0["solved per run, without defects"], c0["pass@1, without defects"]) == ("1", "1", "1")
    assert (c0["tokens per correct (total), all tasks"], c0["tokens per correct (total), without defects"]) == ("320", "160")
    # B_oracle: t1 fails, t2 passes, so excluding t2 leaves nothing solved
    bo = headline["baseline", "B_oracle"]
    assert (bo["pass@1, all tasks"], bo["pass@1, without defects"], bo["solved per run, without defects"]) == ("0.5", "0", "0")
    rows = list(csv.DictReader(open(out / "untestable.csv")))
    assert {r["task"] for r in rows} == {"t2"}
    c0 = next(r for r in rows if r["condition"] == "C0" and r["configuration"] == "baseline")
    assert c0["union_type_mismatch"] == "1"
    oracle = [r for r in rows if r["condition"] == "A_oracle"]
    assert {r["configuration"] for r in oracle} == {"baseline", "thinking"}


def test_classify_failures_needs_the_harness_validation_file(tmp_run, tmp_path):  # noqa: F811
    with pytest.raises(SystemExit, match="study check-harness"):
        classify_failures(analysis_config(tmp_run, tmp_path), [tmp_run], tmp_path / "out")


def test_defect_tasks_include_contradictory_asserts(tmp_path):
    path = tmp_path / "harness_validation.csv"
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["task_id", "stub_outcome", "stub_error", "contradictory_asserts", "humaneval_x_outcome", "humaneval_x_detail"])
        w.writerow(["ok", "pass", "", "", "pass", ""])
        w.writerow(["union", "compile_error", "main.cpp:3:1: error: 'Union_a' does not name a type", "", "", ""])
        w.writerow(["any_int", "pass", "", "12, 13", "failed_test", "assertion"])
    defects = _defect_tasks(path)
    assert sorted(defects) == ["any_int", "union"]
    assert _defect_row("union", defects["union"])[1] == "union_type_undefined"
    assert _defect_row("any_int", defects["any_int"]) == ["any_int", "contradictory_asserts", "test program lines 12, 13"]
