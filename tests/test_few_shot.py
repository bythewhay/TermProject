from pathlib import Path

import pytest
import yaml

from transpile_study.dataset.components.few_shot import build_few_shot
from transpile_study.dataset.components.humaneval_x import humaneval_x_row, humaneval_x_solution, load_humaneval_x
from transpile_study.shared.tasks import Task

RAW = Path("data/raw")
EXAMPLES = Path("prompts/fewshot/examples.yaml")


def entries():
    return yaml.safe_load(EXAMPLES.read_text(encoding="utf-8"))["tasks"]


def test_few_shot_examples_are_the_drawn_humaneval_x_tasks():
    # spec §1: HumanEval_14 plus the seeded draw (seed 680), in HumanEval-number order
    assert [e["task_id"] for e in entries()] == [
        "HumanEval_14_all_prefixes", "HumanEval_28_concatenate", "HumanEval_153_Strongest_Extension"]


@pytest.mark.skipif(not (RAW / "humaneval-x").exists(), reason="run `study fetch` first")
def test_few_shot_examples_are_humaneval_x_verbatim():
    rows = load_humaneval_x(RAW)
    for e in entries():
        task = Task(e["task_id"], "humaneval", "f", "", "", "", "", None, "", "f")
        assert e["cpp"].strip() == humaneval_x_solution(humaneval_x_row(task, rows)).strip(), e["task_id"]


ROW = {"task_id": "CPP/1", "declaration": "#include<string>\nint f(int x){\n", "canonical_solution": "    return x;\n}\n"}


def spec_file(tmp_path: Path, task_id: str, cpp: str) -> Path:
    path = tmp_path / "examples.yaml"
    path.write_text(yaml.safe_dump({"tasks": [{"task_id": task_id, "cpp": cpp}]}))
    return path


def test_build_few_shot_rejects_an_edited_example(tmp_path):
    task = Task("HumanEval_1_f", "humaneval", "f", "", "", "", "", "def f(x): return x", "", "f")
    edited = humaneval_x_solution(ROW).replace("return x", "return  x")
    with pytest.raises(SystemExit, match="HumanEval_1_f"):   # the sandbox (None) is never reached
        build_few_shot(None, {}, spec_file(tmp_path, task.task_id, edited), {task.task_id: task}, [ROW])


def test_build_few_shot_rejects_an_mbpp_example(tmp_path):
    task = Task("mbpp_1_f", "mbpp", "f", "", "", "", "", "def f(x): return x", "", "f")
    with pytest.raises(SystemExit, match="mbpp_1_f"):
        build_few_shot(None, {}, spec_file(tmp_path, task.task_id, humaneval_x_solution(ROW)), {task.task_id: task}, [ROW])
