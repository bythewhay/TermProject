import csv
import json
from collections import Counter
from dataclasses import replace
from types import SimpleNamespace
from pathlib import Path

import pytest
import yaml

from transpile_study.dataset.components.selection import screen
from transpile_study.dataset.select import _write_reference_check, build_dataset, check_corrected, reference_failures
from transpile_study.shared.tasks import Task, load_selected_tasks, load_tasks, save_tasks

RAW = Path("data/raw")


def task(tid="mbpp_3_x", prompt="// Write a cppthon function.\nlong f(long x) {\n",
         tests="}\nint main() {\n    auto candidate = f;\n    assert(candidate(1) == 1);\n}\n"):
    return Task(tid, "mbpp", "f", prompt, "long f(long x)", tests, "", "def f(x): return x", "", "f")


def test_screen_records_each_task_once_under_its_first_criterion():
    kept, ex = screen([task("ok"), task("noh", tests=""),
                       replace(task("opt"), cpp_signature="std::optional<long> f(long x)", reference_python=None),
                       replace(task("uni"), cpp_signature="long f(std::vector<Union_long_float> x)"),
                       replace(task("noref"), reference_python=None)])
    assert [k.task_id for k in kept] == ["ok", "uni"]   # harness-defect tasks stay (Decision 1)
    assert [(e.task_id, e.criterion) for e in ex] == [("noh", "a"), ("opt", "c"), ("noref", "d")]


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_saved_tasks_round_trip(tmp_path):
    tasks = load_tasks(RAW)[:3]
    save_tasks(tasks, tmp_path / "t.jsonl")
    assert load_selected_tasks(tmp_path / "t.jsonl") == tasks


@pytest.mark.sandbox
@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_build_dataset_on_fetched_data(sandbox, tmp_path):   # slow: ~480 sandbox runs
    keys = ("tasks_file", "few_shot_file", "exclusions_file", "corrections_file", "summary_file", "reference_check_file")
    names = ("tasks.jsonl", "fewshot.jsonl", "exclusions.csv", "corrections.csv", "summary.json", "reference_check.csv")
    build_dataset("configs/experiment.yaml", {k: str(tmp_path / n) for k, n in zip(keys, names)})
    summary = json.loads((tmp_path / "summary.json").read_text())
    assert summary["excluded"] == {"c": 41, "d": 2, "few_shot": 3}   # criterion (b) is recorded, not applied
    assert summary["kept"] == {"humaneval": 152, "mbpp": 360}
    assert summary["reference_fails"] == 14
    assert summary["reference_corrected"] == 14
    with open(tmp_path / "reference_check.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    outcomes = Counter(r["reference_outcome"] for r in rows)
    corrected_outcomes = Counter(r["reference_corrected_outcome"] for r in rows)
    assert outcomes == {"pass": 498, "fail": 14}
    assert corrected_outcomes == {"": 498, "pass": 14}
    assert summary["prompts_corrected"] == 122   # all MBPP; no HumanEval prompt says "cppthon"
    assert summary["corrections"]["global_reference"] == 512 + 3   # every harness, verified on all 558
    assert summary["corrections"]["typing_import"] == 18   # 9 tasks, prompt and reference
    assert all("auto candidate = ::" in t.cpp_tests for t in load_selected_tasks(tmp_path / "tasks.jsonl"))


def test_reference_failures_exits_when_a_check_raises():
    tasks = [task("a"), task("b"), task("c")]

    def check(t):
        if t.task_id == "b":
            raise RuntimeError("docker died")
        return SimpleNamespace(passed=t.task_id != "c", detail="exit_1")

    with pytest.raises(SystemExit, match=r"\['b'\]"):
        reference_failures(tasks, check, 2)
    assert reference_failures([task("a"), task("c")], check, 2) == {"c": "reference fails its Python tests (exit_1)"}


def test_reference_check_records_the_corrected_outcome(tmp_path):
    tasks = [task("a"), replace(task("b"), reference_python_corrected="c"), task("c")]
    failed = {"b": "reference fails its Python tests (exit_1)", "c": "reference fails its Python tests (exit_1)"}
    _write_reference_check(tasks, failed, tmp_path / "reference_check.csv")
    with open(tmp_path / "reference_check.csv", newline="") as f:
        rows = [tuple(r.values()) for r in csv.DictReader(f)]
    assert rows == [("a", "pass", "", ""), ("b", "fail", failed["b"], "pass"), ("c", "fail", failed["c"], "")]


def test_check_corrected_exits_naming_a_failing_corrected_reference():
    tasks = [replace(task("good"), reference_python_corrected="ok"), replace(task("bad"), reference_python_corrected="no"),
             task("plain")]
    checked = []

    def check(t):
        checked.append(t.reference_python_corrected)
        return SimpleNamespace(passed=t.reference_python_corrected == "ok", detail="exit_1")

    with pytest.raises(SystemExit, match="bad"):
        check_corrected(tasks, check, 2)
    assert sorted(checked) == ["no", "ok"]   # the task without a corrected reference is not checked


class Reached(Exception):
    """build_dataset got past its checks of the corrections and the few-shot source, to the first sandbox work."""


def stop_at_the_reference_check(monkeypatch):
    def reached(*args, **kwargs):
        raise Reached
    monkeypatch.setattr("transpile_study.dataset.select.reference_failures", reached)


def corrections_with(tmp_path, entry: dict) -> str:
    entries = yaml.safe_load(Path("corrections/references_corrected.yaml").read_text())["tasks"] + [entry]
    path = tmp_path / "references_corrected.yaml"
    path.write_text(yaml.safe_dump({"tasks": entries}))
    return str(path)


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_build_dataset_refuses_edited_few_shot_cpp_before_any_sandbox_work(tmp_path, monkeypatch):
    stop_at_the_reference_check(monkeypatch)
    source = yaml.safe_load(Path("prompts/fewshot/examples.yaml").read_text())
    source["tasks"][1]["cpp"] += "// edited by hand\n"
    (tmp_path / "examples.yaml").write_text(yaml.safe_dump(source))
    with pytest.raises(SystemExit, match="HumanEval_28_concatenate: C\\+\\+ differs from HumanEval-X"):
        build_dataset("configs/experiment.yaml", {"few_shot_source": str(tmp_path / "examples.yaml")})


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_build_dataset_accepts_a_reference_correction_for_a_few_shot_task(tmp_path, monkeypatch):
    # the few-shot Python examples start from the corrected reference wherever one exists (spec §3)
    stop_at_the_reference_check(monkeypatch)
    path = corrections_with(tmp_path, {"task_id": "HumanEval_28_concatenate", "replace": "''.join(strings)",
                                       "with": '"".join(strings)', "note": "test entry"})
    with pytest.raises(Reached):
        build_dataset("configs/experiment.yaml", {"reference_corrections": path})


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_build_dataset_refuses_a_reference_correction_for_an_excluded_task(tmp_path, monkeypatch):
    stop_at_the_reference_check(monkeypatch)
    path = corrections_with(tmp_path, {"task_id": "HumanEval_12_longest", "replace": "return None",
                                       "with": "return (None)", "note": "test entry"})   # criterion (c)
    with pytest.raises(SystemExit, match=r"\['HumanEval_12_longest'\]"):
        build_dataset("configs/experiment.yaml", {"reference_corrections": path})
