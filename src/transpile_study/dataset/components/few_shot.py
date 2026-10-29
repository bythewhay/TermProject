"""Few-shot examples: prepared references and HumanEval-X's C++, both verified (design doc §4.3)."""

from pathlib import Path

import yaml

from transpile_study.dataset.components.humaneval_x import humaneval_x_row, humaneval_x_solution
from transpile_study.shared.cpp import assemble, cpp_harness, evaluate_cpp
from transpile_study.shared.python_tests import run_python_tests
from transpile_study.shared.righttyper import prepare_input
from transpile_study.shared.sandbox.runner import Sandbox
from transpile_study.shared.tasks import FewShotExample, Task


def check_few_shot_cpp(spec_path: Path, tasks: dict[str, Task], hx_rows: list[dict]) -> None:
    """Exits naming the example if it is not a HumanEval task or its C++ is not HumanEval-X's solution verbatim.
    Needs no sandbox, so `study dataset` runs it before its sandbox checks."""
    for spec in yaml.safe_load(Path(spec_path).read_text(encoding="utf-8"))["tasks"]:
        task = tasks[spec["task_id"]]
        if task.source != "humaneval":
            raise SystemExit(f"few-shot example {task.task_id}: not a HumanEval task, so HumanEval-X has no solution")
        if spec["cpp"].strip() != humaneval_x_solution(humaneval_x_row(task, hx_rows)).strip():
            raise SystemExit(f"few-shot example {task.task_id}: C++ differs from HumanEval-X's solution")


def build_few_shot(sandbox: Sandbox, cfg: dict, spec_path: Path, tasks: dict[str, Task],
                   hx_rows: list[dict]) -> list[FewShotExample]:
    """`tasks` holds the corrected tasks. Exits naming the example if check_few_shot_cpp refuses it (before any
    sandbox work), or if its reference or its C++ fails."""
    check_few_shot_cpp(spec_path, tasks, hx_rows)
    specs = yaml.safe_load(Path(spec_path).read_text(encoding="utf-8"))["tasks"]
    examples = []
    for spec in specs:
        task = tasks[spec["task_id"]]
        cpp = spec["cpp"].strip() + "\n"
        reference = run_python_tests(sandbox, cfg, task.run_reference or "", task.python_tests)
        if not reference.passed:
            raise SystemExit(f"few-shot example {task.task_id}: reference fails its Python tests ({reference.detail})")
        outcome = evaluate_cpp(sandbox, cfg, assemble(cpp, cpp_harness(task.cpp_prompt, task.cpp_tests)))
        if outcome.outcome != "pass":
            raise SystemExit(f"few-shot example {task.task_id}: C++ fails its harness "
                             f"({outcome.outcome}, {outcome.detail})\n{outcome.log}")
        prepared = prepare_input(sandbox, cfg, task.run_reference, task.python_tests, task.entry_point)
        examples.append(FewShotExample(task.task_id, task.cpp_prompt, task.python_prompt, task.cpp_signature,
                                       prepared.code, cpp.rstrip("\n")))
    return examples
