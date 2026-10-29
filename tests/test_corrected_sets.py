from pathlib import Path

import pytest

from transpile_study.dataset.components.corrected_sets import (
    entries_outside, load_humaneval_x_corrected, load_reference_edits,
)
from transpile_study.dataset.components.corrections import correct_task
from transpile_study.shared.python_tests import run_python_tests
from transpile_study.shared.tasks import Task, load_tasks

RAW = Path("data/raw")
REFERENCES = Path("corrections/references_corrected.yaml")

# spec §3: the 14 references MBPP sanitized and HumanEval do not get right for MultiPL-E's typed tests
SPEC_CORRECTIONS = {
    "mbpp_255_combinations_colors", "mbpp_257_swap_numbers", "mbpp_259_maximize_elements",
    "mbpp_310_string_to_tuple", "mbpp_401_add_nested_tuples", "mbpp_417_group_tuples",
    "mbpp_444_trim_tuple", "mbpp_445_index_multiplication", "mbpp_560_union_elements",
    "mbpp_783_rgb_to_hsv", "mbpp_737_check_str", "mbpp_787_text_match_three",
    "mbpp_794_text_starta_endb", "HumanEval_151_double_the_difference",
}


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "edits.yaml"
    path.write_text(text)
    return path


def test_load_reference_edits_reads_replace_and_with(tmp_path):
    path = write(tmp_path, "tasks:\n  - task_id: t\n    replace: old\n    with: new\n    note: why, Claude\n")
    assert load_reference_edits(path) == {"t": ("old", "new")}


@pytest.mark.parametrize("note", ["", "    note: ''\n"])
def test_load_reference_edits_rejects_an_entry_without_a_note(tmp_path, note):
    path = write(tmp_path, "tasks:\n  - task_id: t\n    replace: old\n    with: new\n" + note)
    with pytest.raises(SystemExit, match="entry t lacks note"):
        load_reference_edits(path)


def test_load_reference_edits_rejects_a_repeated_task(tmp_path):
    entry = "  - task_id: twice\n    replace: old\n    with: new\n    note: why\n"
    with pytest.raises(SystemExit, match="twice"):
        load_reference_edits(write(tmp_path, "tasks:\n" + entry + entry))


def test_the_committed_file_lists_the_spec_corrections():
    assert set(load_reference_edits(REFERENCES)) == SPEC_CORRECTIONS


@pytest.mark.sandbox
@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_every_corrected_reference_passes_its_tests(sandbox, cfg):
    tasks = [correct_task(t)[0] for t in load_tasks(RAW, load_reference_edits(REFERENCES))]
    corrected = [t for t in tasks if t.reference_python_corrected is not None]
    assert {t.task_id for t in corrected} == SPEC_CORRECTIONS
    for t in corrected:
        assert run_python_tests(sandbox, cfg, t.reference_python_corrected, t.python_tests).passed, t.task_id
        assert not run_python_tests(sandbox, cfg, t.reference_python, t.python_tests).passed, t.task_id   # needed


def test_entries_outside_names_an_entry_for_an_excluded_task():
    tasks = [Task(i, "mbpp", "f", "", "", "", "", None, "", "f") for i in ("a", "b")]
    assert entries_outside(["a", "zz"], tasks) == ["zz"]


@pytest.mark.parametrize("note", ["", "    note: ''\n"])
def test_load_humaneval_x_corrected_rejects_an_entry_without_a_note(tmp_path, note):
    path = write(tmp_path, "tasks:\n  - task_id: HumanEval_1_f\n    cpp: |\n      int f(){ return 1; }\n" + note)
    with pytest.raises(SystemExit, match="HumanEval_1_f"):
        load_humaneval_x_corrected(path)


def test_load_humaneval_x_corrected_reads_the_solution(tmp_path):
    path = write(tmp_path, "tasks:\n  - task_id: HumanEval_1_f\n    cpp: |\n      int f(){ return 1; }\n    note: why\n")
    assert load_humaneval_x_corrected(path) == {"HumanEval_1_f": "int f(){ return 1; }\n"}
