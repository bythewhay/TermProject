"""HumanEval-X's hand-written C++ solutions (data/raw/humaneval-x/cpp.jsonl): harness validation in
`study check-harness`, and the few-shot examples `study dataset` verifies."""

import json
from pathlib import Path

from transpile_study.shared.adapter import assemble_adapted
from transpile_study.shared.cpp import cpp_harness
from transpile_study.shared.tasks import Task, cpp_function_name


def load_humaneval_x(raw_dir: str | Path) -> list[dict]:
    text = (Path(raw_dir) / "humaneval-x" / "cpp.jsonl").read_text(encoding="utf-8")
    return [json.loads(ln) for ln in text.splitlines() if ln.strip()]


def humaneval_x_solution(row: dict) -> str:
    return row["declaration"] + row["canonical_solution"]


def humaneval_x_name(row: dict) -> str:
    """The function name on the declaration's last line (HumanEval-X misspells five of them)."""
    return cpp_function_name(row["declaration"].rstrip().splitlines()[-1])


def humaneval_x_row(task: Task, rows: list[dict]) -> dict:
    number = task.task_id.split("_")[1]
    return next(r for r in rows if r["task_id"] == f"CPP/{number}")


def humaneval_x_tu(task: Task, row: dict, solution: str | None = None) -> str:
    """HumanEval-X's solution (or `solution`, a corrected one with the same function name) wrapped to the
    harness's signature; raises AdapterError."""
    return assemble_adapted(solution if solution is not None else humaneval_x_solution(row), humaneval_x_name(row),
                            task.cpp_signature, cpp_harness(task.cpp_prompt, task.cpp_tests))
