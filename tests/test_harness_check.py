import json
from pathlib import Path

import pytest
import yaml

from transpile_study.dataset.components.corrections import correct_task
from transpile_study.dataset.components.selection import screen
from transpile_study.dataset.components.corrected_sets import load_humaneval_x_corrected
from transpile_study.dataset.components.humaneval_x import (
    humaneval_x_name, humaneval_x_row, humaneval_x_solution, humaneval_x_tu, load_humaneval_x,
)
from transpile_study.dataset.harness_check import check_harness, contradictory_asserts, stub_compiles, stub_source
from transpile_study.shared.cpp import evaluate_cpp
from transpile_study.shared.tasks import Task, cpp_function_name, load_tasks

RAW = Path("data/raw")
needs_data = pytest.mark.skipif(not (RAW / "humaneval-x").exists(), reason="run `study fetch` first")

# report/notes.md, "Harness defects": the kept tasks whose test program cannot compile as published.
HARNESS_DEFECTS = {
    "HumanEval_103_rounded_avg", "HumanEval_125_split_words", "HumanEval_137_compare_one",
    "mbpp_65_recursive_list_sum", "mbpp_253_count_integer", "mbpp_278_count_first_elements", "mbpp_294_max_val",
    "mbpp_297_flatten_list", "mbpp_410_min_val", "mbpp_419_round_and_sum", "mbpp_462_combinations_list",
    "mbpp_585_expensive_items", "mbpp_568_empty_list", "mbpp_230_replace_blank", "mbpp_563_extract_values",
}


def test_humaneval_x_solution_concatenates_declaration_and_solution():
    row = {"declaration": "int f(int x){\n", "canonical_solution": "    return x;\n}\n"}
    assert humaneval_x_solution(row) == "int f(int x){\n    return x;\n}\n"


def test_humaneval_x_name_reads_the_declarations_last_line():
    row = {"declaration": "#include<string>\nusing namespace std;\nstring filp_case(string str){\n"}
    assert humaneval_x_name(row) == "filp_case"


def test_stub_source_puts_the_stub_after_the_includes_and_before_the_tests():
    t = Task("mbpp_1_f", "mbpp", "f", "#include<assert.h>\n// doc\nlong f(long x) {\n", "long f(long x)",
             "}\nint main() {\n    auto candidate = ::f;\n}\n", "", None, "", "f")
    assert stub_source(t) == ("#include<assert.h>\nlong f(long x) { return {}; }\n"
                              "int main() {\n    auto candidate = ::f;\n}\n")


def test_contradictory_asserts_treat_equal_float_spellings_as_the_same_call():
    tests = ("}\nint main() {\n    auto candidate = ::any_int;\n"
             "    assert(candidate((float(2)), (float(3)), (float(1))) == (true));\n"
             "    assert(candidate((float(3)), (float(4)), (float(7))) == (true));\n"
             "    assert(candidate((3.0f), (float(4)), (float(7))) == (false));\n}\n")
    assert contradictory_asserts(tests) == [5, 6]


def test_contradictory_asserts_keep_spaces_inside_strings_and_ignore_repeats():
    tests = ('    assert(candidate(("Example")) == ("Example"));\n'
             '    assert(candidate(("Exa   mple")) == ("Exa-mple"));\n'
             '    assert(candidate((2.5f)) == (float(1)));\n'
             '    assert(candidate((2.50f)) == (1.0f));\n'
             '    assert(candidate((2.5f)) == (1.0f));\n')
    assert contradictory_asserts(tests) == []


@needs_data
def test_only_any_int_has_contradictory_asserts():
    assert [t.task_id for t in corrected_kept() if contradictory_asserts(t.cpp_tests)] == ["HumanEval_92_any_int"]


def corrected_kept():
    tasks = [correct_task(t)[0] for t in load_tasks(RAW)]
    return screen(tasks)[0]


def hx_rows():
    return load_humaneval_x(RAW)


HX_CORRECTED = Path("corrections/humaneval_x_corrected.yaml")
# spec §2: HumanEval-X solutions that pass HumanEval-X's own tests but not MultiPL-E's
HX_CORRECTIONS = [
    "HumanEval_8_sum_product", "HumanEval_20_find_closest_elements", "HumanEval_71_triangle_area",
    "HumanEval_87_get_row", "HumanEval_107_even_odd_palindrome", "HumanEval_111_histogram",
    "HumanEval_112_reverse_delete", "HumanEval_127_intersection", "HumanEval_155_even_odd_count",
]


def defined_name(cpp: str) -> str:
    """The function a solution defines: the name on its first line that opens a function body."""
    return cpp_function_name(next(ln for ln in cpp.splitlines() if "(" in ln and ln.rstrip().endswith("{")))


@needs_data
def test_the_committed_file_lists_nine_corrections():
    corrected = load_humaneval_x_corrected(HX_CORRECTED)
    assert sorted(corrected) == sorted(HX_CORRECTIONS)
    rows = hx_rows()
    for task_id, cpp in corrected.items():
        number = task_id.split("_")[1]
        assert defined_name(cpp) == humaneval_x_name(next(r for r in rows if r["task_id"] == f"CPP/{number}")), task_id


@pytest.mark.sandbox
@needs_data
@pytest.mark.parametrize("task_id", HX_CORRECTIONS)
def test_corrected_humaneval_x_solution_passes_where_the_published_one_fails(sandbox, cfg, task_id):
    task = next(t for t in corrected_kept() if t.task_id == task_id)
    row = humaneval_x_row(task, hx_rows())
    assert evaluate_cpp(sandbox, cfg, humaneval_x_tu(task, row)).outcome != "pass"
    corrected = load_humaneval_x_corrected(HX_CORRECTED)[task_id]
    assert evaluate_cpp(sandbox, cfg, humaneval_x_tu(task, row, corrected)).outcome == "pass"


@needs_data
def test_humaneval_x_row_matches_by_number():
    task = next(t for t in corrected_kept() if t.task_id == "HumanEval_27_flip_case")
    assert humaneval_x_row(task, hx_rows())["task_id"] == "CPP/27"


@pytest.mark.sandbox
@needs_data
@pytest.mark.parametrize("task_id", ["HumanEval_0_has_close_elements", "HumanEval_27_flip_case"])
def test_humaneval_x_solution_passes_the_harness(sandbox, cfg, task_id):
    task = next(t for t in corrected_kept() if t.task_id == task_id)
    tu = humaneval_x_tu(task, humaneval_x_row(task, hx_rows()))
    assert evaluate_cpp(sandbox, cfg, tu).outcome == "pass"


@pytest.mark.sandbox
@needs_data
def test_stub_failures_are_the_documented_harness_defects(sandbox, cfg):
    failing = {t.task_id for t in corrected_kept() if not stub_compiles(sandbox, cfg, t)[0]}
    assert failing == HARNESS_DEFECTS


@needs_data
def test_check_harness_refuses_a_corrected_solution_for_a_task_it_does_not_check(tmp_path, monkeypatch):
    def reached(*args, **kwargs):
        raise AssertionError("check-harness started checking tasks")
    monkeypatch.setattr("transpile_study.dataset.harness_check.run_parallel", reached)
    entries = yaml.safe_load(HX_CORRECTED.read_text())["tasks"]
    entries.append({"task_id": "HumanEval_14_all_prefixes", "note": "test entry", "cpp": entries[0]["cpp"]})  # few-shot
    (tmp_path / "hx.yaml").write_text(yaml.safe_dump({"tasks": entries}))
    cfg = yaml.safe_load(Path("configs/experiment.yaml").read_text())
    cfg["dataset"]["humaneval_x_corrections"] = str(tmp_path / "hx.yaml")
    (tmp_path / "experiment.yaml").write_text(yaml.safe_dump(cfg))
    with pytest.raises(SystemExit, match=r"\['HumanEval_14_all_prefixes'\]"):
        check_harness(str(tmp_path / "experiment.yaml"))
