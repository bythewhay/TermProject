"""End to end on the records the executor really writes: `study run` (RunExecutor) -> evaluate_run ->
write_analysis -> classify_failures -> detect_run -> write_analysis again, with a fake model, a fake sandbox
and a fake clock, so it needs no GPU and no Docker.

The three tasks cover a plain task, HumanEval_23's name split (Python `strlen`, C++ `string_length`) and a
harness-defect task whose tests use an undefined `Union_` type, so every C++ program of it fails to compile.
"""
import csv
import itertools
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path

import pytest
import yaml

from transpile_study.analysis.classify import classify_failures
from transpile_study.analysis.report import write_analysis
from transpile_study.control.components.progress import progress
from transpile_study.detect.stage import detect_run
from transpile_study.evaluate.stage import evaluate_run
from transpile_study.run.components.py2many import Transpile
from transpile_study.run.orchestrate import Collaborators, RunExecutor
from transpile_study.shared.inference.client import ChatResult
from transpile_study.shared.records import JsonlLog, run_path
from transpile_study.shared.righttyper import Annotation
from transpile_study.shared.sandbox.runner import SandboxResult, StepResult
from transpile_study.shared.tasks import FewShotExample, Task, save_few_shot, save_tasks

REPO = Path(__file__).resolve().parents[1]
UNION_ERROR = "main.cpp:9:22: error: 'Union_long_x' was not declared in this scope"


def make_task(task_id: str, source: str, entry_point: str, cpp_name: str, test_arg: str = "1") -> Task:
    signature = f"long {cpp_name}(long x)"
    return Task(
        task_id=task_id, source=source, entry_point=entry_point,
        cpp_prompt=f"#include<assert.h>\n#include<bits/stdc++.h>\n{signature} {{\n", cpp_signature=signature,
        cpp_tests=f"}}\nint main() {{\n    auto candidate = ::{cpp_name};\n    assert(candidate({test_arg}) == 1);\n}}\n",
        python_prompt=f"def {entry_point}(x: int) -> int:\n",
        reference_python=f"def {entry_point}(x: int) -> int:\n    return x\n",
        python_tests=f"def check(candidate):\n    assert candidate(1) == 1\n\ndef test_check():\n    check({entry_point})\n",
        cpp_name=cpp_name,
    )


TASKS = [
    make_task("HumanEval_1_f", "humaneval", "first", "first"),
    make_task("HumanEval_23_strlen", "humaneval", "strlen", "string_length"),
    make_task("mbpp_65_recursive_list_sum", "mbpp", "recursive_list_sum", "recursive_list_sum", "Union_long_x(1)"),
]
DEFECT = "mbpp_65_recursive_list_sum"
THINK = ("<think>\nLet me draft it in Python first:\n```python\ndef helper(a):\n    if a and not None:\n"
         "        return [i for i in a]\n```\n</think>\n\n")


def chat(messages, *, thinking, sampling, max_tokens, seed) -> ChatResult:
    """Answers every call type with one Python and one C++ block for the task the prompt is about."""
    user = messages[-1]["content"]
    (task,) = [t for t in TASKS if t.cpp_signature in user or f"def {t.entry_point}(x: int)" in user]
    raw = (THINK if thinking else "") + (f"```python\ndef {task.entry_point}(x: int) -> int:\n    return x\n```\n\n"
                                         f"```cpp\nlong {task.cpp_name}(long x) {{ return x; }}\n```")
    return ChatResult(raw=raw, finish_reason="stop", prompt_tokens=100, completion_tokens=50,
                      reasoning_tokens=30 if thinking else 0, output_tokens=20 if thinking else 50, cached_tokens=0,
                      prompt_ms=10.0, predicted_ms=500.0, wall_s=0.5)


class FakeSandbox:
    """Every step succeeds in 0.25 s, except compiling a program whose harness uses the undefined Union type."""

    def __init__(self):
        self.files: list[dict[str, str]] = []

    def run(self, files, steps, collect=()):
        self.files.append(files)
        results = []
        for step in steps:
            broken = step.name == "compile" and "Union_long_x" in files.get("main.cpp", "")
            results.append(StepResult(step.name, 1 if broken else 0, False, 0.25, "", UNION_ERROR if broken else ""))
            if broken:
                break
        return SandboxResult(results, {})


def read_csv(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


@pytest.fixture(scope="module")
def e2e(tmp_path_factory):
    root = tmp_path_factory.mktemp("e2e")
    with pytest.MonkeyPatch.context() as mp:
        mp.chdir(root)
        Path("harness").symlink_to(REPO / "harness")   # the adapter reads harness/adapters/convert.hpp
        save_tasks(TASKS, Path("data/tasks/tasks.jsonl"))
        save_few_shot([FewShotExample("ex", "int h(int y) {\n", "def h(y: int) -> int:\n", "int h(int y)",
                                      "def h(y: int) -> int:\n    return y\n", "int h(int y) { return y; }")],
                      Path("data/tasks/fewshot.jsonl"))
        with open("data/tasks/harness_validation.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["task_id", "stub_outcome", "stub_error", "contradictory_asserts", "humaneval_x_outcome",
                        "humaneval_x_detail"])
            w.writerows([["HumanEval_1_f", "pass", "", "", "pass", ""], ["HumanEval_23_strlen", "pass", "", "", "pass", ""],
                         [DEFECT, "compile_error", UNION_ERROR, "", "", ""]])
        cfg = yaml.safe_load((REPO / "configs" / "experiment.yaml").read_text())
        cfg["prompts"] = {k: str(REPO / v) for k, v in cfg["prompts"].items()}
        Path("experiment.yaml").write_text(yaml.safe_dump(cfg))

        ticks = itertools.count()

        def now() -> str:   # one second per reading
            return datetime.fromtimestamp(1_800_000_000 + next(ticks), UTC).isoformat(timespec="milliseconds")

        @contextmanager
        def open_model():
            yield chat

        collaborators = Collaborators(
            open_model=open_model,
            annotate=lambda code, task: Annotation("annotated", None, code, [], 0, 0.4, 0, ""),
            transpile=lambda code, task: Transpile(
                "ok", None, f"#include <vector>\ninline int {task.entry_point}(int x) {{\nreturn x;\n}}\n", 0.3, ""),
            gpu=dict, now=now)
        path = run_path("debug-e2e", 1)
        sandbox = FakeSandbox()
        out = {
            "cfg": cfg, "path": path, "sandbox": sandbox,
            "run": RunExecutor("experiment.yaml", "debug-e2e", 1, collaborators=collaborators).execute(TASKS),
            "evaluate": evaluate_run("experiment.yaml", path, sandbox=sandbox),
        }
        write_analysis("experiment.yaml", [path], Path("results/e2e"))
        classify_failures("experiment.yaml", [path], Path("results/e2e"))
        detect_run("experiment.yaml", path, count_tokens=len)
        write_analysis("experiment.yaml", [path], Path("results/e2e-drafts"))
        out["progress"] = progress("debug-e2e", cfg, [1], [t.task_id for t in TASKS])
        yield root, out


def records(root: Path, path: Path, name: str) -> list[dict]:
    return JsonlLog(root / path / f"{name}.jsonl").records()


def test_the_executor_writes_every_step_once(e2e):
    root, out = e2e
    assert out["run"] == "finished" and out["evaluate"] == "finished"
    counts = {name: len(records(root, out["path"], name)) for name in ("calls", "annotations", "transpiles", "evals")}
    # per (task, config): C0, S1, B, BO calls; S1 annotation + transpile; 5 evals. Per task: the reference's
    # annotation + transpile and A_oracle.
    assert counts == {"calls": 3 * 3 * 4, "annotations": 3 * 3 + 3, "transpiles": 3 * 3 + 3, "evals": 3 * 3 * 5 + 3}
    (p,) = out["progress"]
    assert (p.units_done, p.units_total, p.evals_done, p.evals_total, p.duplicates) == (30, 30, 48, 48, 0)


def test_strlen_is_extracted_and_adapted_by_its_two_names(e2e):
    root, out = e2e
    calls = [c for c in records(root, out["path"], "calls") if c["task_id"] == "HumanEval_23_strlen"]
    assert {c["extraction"] for c in calls} == {"ok"}
    adapted = [f["main.cpp"] for f in out["sandbox"].files
               if "namespace tool" in f.get("main.cpp", "") and "string_length" in f["main.cpp"]]
    assert len(adapted) == 3 + 1   # A in each configuration, and A_oracle
    assert all("long string_length(long p0) {" in tu and "tool::strlen(a0)" in tu for tu in adapted)


def test_the_union_harness_defect_fails_to_compile_and_is_classified(e2e):
    root, out = e2e
    evals = records(root, out["path"], "evals")
    defect = {(e["condition"], e["config"]): e["outcome"] for e in evals if e["task_id"] == DEFECT}
    assert {o for (c, _), o in defect.items() if c != "S1_python"} == {"compile_error"}
    assert {o for (c, _), o in defect.items() if c == "S1_python"} == {"pass"}
    assert {e["outcome"] for e in evals if e["task_id"] != DEFECT} == {"pass"}
    causes = read_csv(root / "results/e2e/untestable.csv")
    assert len(causes) == 5 * 3 and {r["task"] for r in causes} == {DEFECT}
    assert all(r["union_type_undefined"] == "1" and r["pass"] == "0" for r in causes)
    assert "union_type_undefined" in (root / "results/e2e/untestable.md").read_text()


def test_analysis_outputs_and_key_values(e2e):
    root, _ = e2e
    out = root / "results/e2e"
    names = {p.name for p in out.iterdir()}
    assert {"summary.md", "completeness.csv", "performance.csv", "rq1.csv", "rq2.csv", "rq3.csv", "annotation.csv",
            "support.csv", "untestable.md", "untestable.csv"} <= names
    assert "python_drafts.csv" not in names                    # no detections yet
    assert "INCOMPLETE" not in (out / "summary.md").read_text()
    (row,) = read_csv(out / "completeness.csv")
    assert (row["units planned"], row["units not done"], row["evaluations pending"]) == ("30", "0", "0")
    perf = {(r["configuration"], r["condition"]): r for r in read_csv(out / "performance.csv") if r["subset"] == "combined"}
    assert float(perf["baseline", "C0"]["pass@1"]) == pytest.approx(2 / 3)   # the defect task fails
    # Decision 18 on the fake clock (1 s per reading; each step takes one second, back to back):
    # S1 call 0-1, RightTyper 2-3, py2many 4-5, B call 6-7.
    walls = {cond: float(perf["baseline", cond]["wall seconds"]) for cond in ("C0", "A", "B")}
    assert walls == {"C0": 1.0, "A": 5.0, "B": 6.0}


def test_detections_feed_the_python_draft_tables(e2e):
    root, out = e2e
    detections = records(root, out["path"], "detections")
    assert len(detections) == 3 * 3 and all(d["has_draft"] for d in detections)   # thinking C0, B and BO per task
    assert {d["kind"] for d in detections} == {"C0", "B", "BO"} and {d["config"] for d in detections} == {"thinking"}
    rate = {(r["question"], r["kind"]): r for r in read_csv(root / "results/e2e-drafts/python_drafts.csv")}
    assert set(rate) == {("RQ1", "C0"), ("RQ2", "B"), ("RQ2", "BO")}
    assert all((r["traces"], r["drafted"]) == ("3", "3") for r in rate.values())
