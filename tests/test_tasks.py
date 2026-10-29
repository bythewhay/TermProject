import json
from pathlib import Path

import pytest

from transpile_study.shared.tasks import (
    Task,
    cpp_function_name,
    cpp_signature,
    load_tasks,
    merge_annotations,
    parse_task_name,
    save_tasks,
    select_tasks,
    split_typed_original,
    type_excluded,
    typed_tests,
)

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"


@pytest.mark.parametrize(
    "name, expected",
    [
        ("HumanEval_0_has_close_elements", ("humaneval", 0, "has_close_elements")),
        ("mbpp_6_differ_At_One_Bit_Pos", ("mbpp", 6, "differ_At_One_Bit_Pos")),
        ("mbpp_798__sum", ("mbpp", 798, "_sum")),
    ],
)
def test_parse_task_name(name, expected):
    assert parse_task_name(name) == expected


def test_cpp_signature_is_last_prompt_line_without_brace():
    prompt = (
        "#include<assert.h>\n#include<bits/stdc++.h>\n// Check things.\n"
        "bool has_close_elements(std::vector<float> numbers, float threshold) {\n"
    )
    assert cpp_signature(prompt) == "bool has_close_elements(std::vector<float> numbers, float threshold)"


def test_split_typed_original_returns_prompt_and_solution():
    text = (
        "from typing import List\n\n\ndef f(xs: List[int]) -> int:\n"
        '    """ Doc.\n    """\n'
        "    ### Canonical solution below ###\n"
        "    return min(xs)\n\n"
        "### Unit tests below ###\n"
        "def check(candidate):\n    assert candidate([1]) == 1\n"
    )
    prompt, solution = split_typed_original(text)
    assert prompt == 'from typing import List\n\n\ndef f(xs: List[int]) -> int:\n    """ Doc.\n    """'
    assert solution == "    return min(xs)"


def test_merge_annotations_copies_typed_signature_onto_reference_code():
    typed = (
        "from typing import List, Dict, Tuple\n\n"
        'def smallest_num(xs: List[int]) -> int:\n    """\n\tFind it.\n\t"""\n    pass'
    )
    merged = merge_annotations(typed, "def smallest_num(xs):\n  return min(xs)\n", "smallest_num")
    assert "from typing import List, Dict, Tuple" in merged
    assert "def smallest_num(xs: List[int]) -> int:" in merged
    assert "return min(xs)" in merged


def test_merge_annotations_returns_none_when_entry_point_missing():
    typed = "def f(x: int) -> int:\n    pass"
    assert merge_annotations(typed, "def g(x):\n    return x\n", "f") is None


def test_merge_annotations_returns_none_when_arity_differs():
    typed = "def f(x: int, y: int) -> int:\n    pass"
    assert merge_annotations(typed, "def f(x):\n    return x\n", "f") is None


@pytest.mark.parametrize(
    "signature, excluded",
    [
        ("std::optional<long> f(std::vector<long> x)", True),
        ("long f(std::any x)", True),
        ("std::map<std::string,long> f(std::tuple<long, long> t)", False),
    ],
)
def test_type_excluded(signature, excluded):
    assert type_excluded(signature) is excluded


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_load_tasks_on_fetched_data():
    tasks = load_tasks(RAW)
    by_id = {t.task_id: t for t in tasks}
    assert len(tasks) == 558
    assert sum(t.source == "humaneval" for t in tasks) == 161
    assert sum(type_excluded(t.cpp_signature) for t in tasks) == 41

    he = by_id["HumanEval_0_has_close_elements"]
    assert he.entry_point == "has_close_elements"
    assert he.python_prompt.startswith("from typing import List")
    assert "Canonical solution" not in he.python_prompt
    assert "for idx, elem in enumerate(numbers):" in he.reference_python

    assert "def check(candidate):" in he.python_tests and "check(has_close_elements)" in he.python_tests
    s = by_id["HumanEval_23_strlen"]
    assert (s.entry_point, s.cpp_name) == ("strlen", "string_length")
    assert sum(t.entry_point != t.cpp_name for t in tasks) == 1

    mb = by_id["mbpp_62_smallest_num"]
    assert "def smallest_num(xs: List[int]) -> int:" in mb.reference_python
    assert "return min(xs)" in mb.reference_python

    # MBPP references come from MBPP sanitized, whose signatures MultiPL-E's follow (spec §3)
    assert sum(t.source == "mbpp" and t.reference_python is None for t in tasks) == 2
    assert "def kth_element(arr: List[int], k: int) -> int:" in by_id["mbpp_101_kth_element"].reference_python
    assert all(t.reference_python_corrected is None for t in tasks)


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_load_tasks_applies_an_mbpp_edit_to_the_raw_sanitized_code():
    tasks = load_tasks(RAW, {"mbpp_257_swap_numbers": ("return (a,b)", "return [a,b]")})
    swap = next(t for t in tasks if t.task_id == "mbpp_257_swap_numbers")
    assert "return (a, b)" in swap.reference_python
    assert "return [a, b]" in swap.reference_python_corrected
    assert "def swap_numbers(a: int, b: int) -> List[int]:" in swap.reference_python_corrected
    assert all(t.reference_python_corrected is None for t in tasks if t is not swap)


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_load_tasks_applies_a_humaneval_edit_to_the_canonical_solution():
    tasks = load_tasks(RAW, {"HumanEval_151_double_the_difference": ('"." not in str(i)', "i == int(i)")})
    t = next(t for t in tasks if t.task_id == "HumanEval_151_double_the_difference")
    assert "i == int(i)" in t.reference_python_corrected and "i == int(i)" not in t.reference_python
    assert '"." not in str(i)' in t.reference_python


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
@pytest.mark.parametrize("edit", [("no such text", "x"), ("a", "b")])   # matches nowhere; matches several times
def test_load_tasks_rejects_an_edit_that_does_not_match_exactly_once(edit):
    with pytest.raises(ValueError, match="mbpp_257_swap_numbers"):
        load_tasks(RAW, {"mbpp_257_swap_numbers": edit})


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_load_tasks_rejects_an_edit_that_breaks_the_reference():
    # the edited code no longer parses, so no corrected reference can be built: fail loudly rather than let the
    # oracles fall back to the published reference that fails its tests
    with pytest.raises(ValueError, match="mbpp_257_swap_numbers"):
        load_tasks(RAW, {"mbpp_257_swap_numbers": ("return (a,b)", "return [a,b")})


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_load_tasks_rejects_an_edit_for_an_unknown_task():
    with pytest.raises(ValueError, match="mbpp_9999_nope"):
        load_tasks(RAW, {"mbpp_9999_nope": ("a", "b")})


def test_run_reference_prefers_the_corrected_reference():
    published = Task("t", "mbpp", "f", "", "", "", "", "p", "", "f")
    assert published.run_reference == "p"
    assert Task("t", "mbpp", "f", "", "", "", "", "p", "", "f", reference_python_corrected="c").run_reference == "c"


def test_typed_tests_returns_the_unit_test_section():
    text = "def f(x):\n    ### Canonical solution below ###\n    return x\n\n### Unit tests below ###\ndef check(candidate):\n    assert candidate(1) == 1\n\ndef test_check():\n    check(f)\n"
    assert typed_tests(text) == "def check(candidate):\n    assert candidate(1) == 1\n\ndef test_check():\n    check(f)"


def test_cpp_function_name():
    assert cpp_function_name("std::map<std::string,long> f_2(std::tuple<long, long> t)") == "f_2"


def test_select_tasks_keeps_the_sample_then_the_first_limit(tmp_path, capsys):
    tasks = [Task(f"t{i}", "humaneval", "f", "", "", "", "", None, "", "f") for i in range(4)]
    save_tasks(tasks, tmp_path / "tasks.jsonl")
    (tmp_path / "sample.json").write_text(json.dumps({"task_ids": ["t3", "t1", "t2", "gone"]}))
    assert select_tasks(tmp_path / "tasks.jsonl", None, None) == tasks
    assert select_tasks(tmp_path / "tasks.jsonl", None, 2) == tasks[:2]
    capsys.readouterr()
    assert select_tasks(tmp_path / "tasks.jsonl", str(tmp_path / "sample.json"), 2) == [tasks[1], tasks[2]]
    assert "1 tasks of" in capsys.readouterr().out   # "gone" is not in tasks.jsonl
