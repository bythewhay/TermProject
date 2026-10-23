"""Few-shot examples: prepared references and hand-written C++, both verified (design doc §4.3)."""

from pathlib import Path

import yaml

from transpile_study.shared.cpp import assemble, cpp_harness, evaluate_cpp
from transpile_study.shared.python_tests import run_python_tests
from transpile_study.shared.righttyper import prepare_input
from transpile_study.shared.sandbox.runner import Sandbox
from transpile_study.shared.tasks import FewShotExample, Task


def build_few_shot(sandbox: Sandbox, cfg: dict, spec_path: Path, tasks: dict[str, Task]) -> list[FewShotExample]:
    """`tasks` holds the corrected tasks. Exits naming the example if its reference or its C++ fails."""
    examples = []
    for spec in yaml.safe_load(Path(spec_path).read_text(encoding="utf-8"))["tasks"]:
        task = tasks[spec["task_id"]]
        cpp = spec["cpp"].strip() + "\n"
        reference = run_python_tests(sandbox, cfg, task.reference_python or "", task.python_tests)
        if not reference.passed:
            raise SystemExit(f"few-shot example {task.task_id}: reference fails its Python tests ({reference.detail})")
        outcome = evaluate_cpp(sandbox, cfg, assemble(cpp, cpp_harness(task.cpp_prompt, task.cpp_tests)))
        if outcome.outcome != "pass":
            raise SystemExit(f"few-shot example {task.task_id}: C++ fails its harness "
                             f"({outcome.outcome}, {outcome.detail})\n{outcome.log}")
        prepared = prepare_input(sandbox, cfg, task.reference_python, task.python_tests, task.entry_point)
        examples.append(FewShotExample(task.task_id, task.cpp_prompt, task.python_prompt, task.cpp_signature,
                                       prepared.code, cpp.rstrip("\n")))
    return examples
