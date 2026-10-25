import json
from pathlib import Path

import pytest

from transpile_study.dataset.components.corrections import correct_task
from transpile_study.dataset.components.selection import screen
from transpile_study.dataset.harness_check import (
    contradictory_asserts, humaneval_x_name, humaneval_x_row, humaneval_x_solution, humaneval_x_tu, stub_compiles, stub_source,
)
from transpile_study.shared.cpp import evaluate_cpp
from transpile_study.shared.tasks import Task, load_tasks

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
    return [json.loads(ln) for ln in (RAW / "humaneval-x" / "cpp.jsonl").read_text().splitlines() if ln.strip()]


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
