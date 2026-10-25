"""`study check-harness`: validate each task's C++ harness before any run (design doc §4.1).

Three checks per kept task: the harness compiles against a stub of its published signature, no two of its
asserts expect different results for the same call, and, for HumanEval tasks, it accepts HumanEval-X's
hand-written C++ solution wrapped by the py2many adapter.
"""

import csv
import json
import re
from collections import defaultdict
from pathlib import Path

from transpile_study.shared.adapter import AdapterError, assemble_adapted
from transpile_study.shared.config import load_config
from transpile_study.shared.control import StopFlag
from transpile_study.shared.cpp import compile_step, cpp_harness, evaluate_cpp
from transpile_study.shared.parallel import run_parallel
from transpile_study.shared.sandbox.runner import Sandbox
from transpile_study.shared.tasks import Task, cpp_function_name, load_selected_tasks

COLUMNS = ["task_id", "stub_outcome", "stub_error", "contradictory_asserts", "humaneval_x_outcome", "humaneval_x_detail"]

_ASSERT = re.compile(r"^\s*assert\(candidate\((.*)\) == (.*)\);\s*$")


def stub_source(task: Task) -> str:
    """The harness with the published signature defined as a stub, placed after the prompt's includes."""
    harness = cpp_harness(task.cpp_prompt, task.cpp_tests)
    includes = cpp_harness(task.cpp_prompt, "")
    return includes + f"{task.cpp_signature} {{ return {{}}; }}\n" + harness[len(includes):]


def stub_compiles(sandbox: Sandbox, cfg: dict, task: Task) -> tuple[bool, str]:
    """(ok, first compiler error line) for the harness against a stub of the task's signature."""
    step = compile_step(cfg, "main.cpp", syntax_only=True)
    result = sandbox.run({"main.cpp": stub_source(task)}, [step]).steps[0]
    if not result.timed_out and result.exit_code == 0:
        return True, ""
    if result.timed_out:
        return False, "compile_timeout"
    lines = result.stderr.splitlines()
    return False, next((ln for ln in lines if "error" in ln), lines[0] if lines else f"exit_{result.exit_code}")


def _same_value_spelling(expr: str) -> str:
    """Spell whole-number float literals alike: `float(3)`, `3.0f` and `3.00f` all become `3.0f`."""
    expr = re.sub(r"float\((-?\d+)\)", r"\1.0f", expr)
    return re.sub(r"(?<![\w.])(-?\d+)\.0+f", r"\1.0f", expr)


def contradictory_asserts(tests: str) -> list[int]:
    """1-based lines of asserts that call the candidate with the same arguments as another assert but expect
    a different result, so no solution passes them all (MultiPL-E erases Python's int/float distinction)."""
    expected: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for number, line in enumerate(tests.splitlines(), start=1):
        m = _ASSERT.match(line)
        if m:
            expected[_same_value_spelling(m.group(1))][_same_value_spelling(m.group(2))].append(number)
    return sorted(n for results in expected.values() if len(results) > 1 for lines in results.values() for n in lines)


def humaneval_x_solution(row: dict) -> str:
    return row["declaration"] + row["canonical_solution"]


def humaneval_x_name(row: dict) -> str:
    """The function name on the declaration's last line (HumanEval-X misspells five of them)."""
    return cpp_function_name(row["declaration"].rstrip().splitlines()[-1])


def humaneval_x_row(task: Task, rows: list[dict]) -> dict:
    number = task.task_id.split("_")[1]
    return next(r for r in rows if r["task_id"] == f"CPP/{number}")


def humaneval_x_tu(task: Task, row: dict) -> str:
    """HumanEval-X's solution wrapped to the harness's signature; raises AdapterError."""
    return assemble_adapted(humaneval_x_solution(row), humaneval_x_name(row), task.cpp_signature,
                            cpp_harness(task.cpp_prompt, task.cpp_tests))


def _check(sandbox: Sandbox, cfg: dict, hx_rows: list[dict], task: Task) -> dict[str, str]:
    ok, error = stub_compiles(sandbox, cfg, task)
    record = {"task_id": task.task_id, "stub_outcome": "pass" if ok else "compile_error", "stub_error": error,
              "contradictory_asserts": ", ".join(map(str, contradictory_asserts(task.cpp_tests))),
              "humaneval_x_outcome": "", "humaneval_x_detail": ""}
    if task.source == "humaneval":
        try:
            outcome = evaluate_cpp(sandbox, cfg, humaneval_x_tu(task, humaneval_x_row(task, hx_rows)))
            record["humaneval_x_outcome"], record["humaneval_x_detail"] = outcome.outcome, outcome.detail or ""
        except AdapterError as e:
            record["humaneval_x_outcome"], record["humaneval_x_detail"] = "compile_error", f"adapter:{e}"
    return record


def check_harness(config_path: str, stop: StopFlag | None = None) -> None:
    cfg = load_config(config_path)
    ds = cfg["dataset"]
    sandbox = Sandbox(cfg["sandbox"], label="dataset")
    tasks = load_selected_tasks(ds["tasks_file"])
    hx_rows = [json.loads(ln) for ln in (Path(ds["raw_dir"]) / "humaneval-x" / "cpp.jsonl").read_text(
        encoding="utf-8").splitlines() if ln.strip()]

    records: dict[str, dict[str, str]] = {}
    run_parallel(tasks, lambda t: _check(sandbox, cfg, hx_rows, t), cfg["sandbox"]["dataset_workers"],
                 lambda t, r: records.__setitem__(t.task_id, r), stop)
    if stop and stop.is_set():
        raise SystemExit("stopped before every task was checked; nothing written")
    missing = [t.task_id for t in tasks if t.task_id not in records]
    if missing:
        raise SystemExit(f"harness check did not complete for {len(missing)} tasks: {missing}")

    path = Path(ds["harness_validation_file"])
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(records[t.task_id] for t in tasks)
    stub_failures = sum(r["stub_outcome"] != "pass" for r in records.values())
    contradictions = sum(bool(r["contradictory_asserts"]) for r in records.values())
    hx_failures = sum(r["humaneval_x_outcome"] not in ("", "pass") for r in records.values())
    print(f"checked {len(tasks)} tasks: {stub_failures} stub failures, {contradictions} with contradictory asserts, "
          f"{hx_failures} HumanEval-X non-passes; wrote {path}")
