"""Few-shot turns and extraction targets for the main run's LLM calls."""
from __future__ import annotations

from collections.abc import Sequence

from transpile_study.shared.prompts import user_prompt
from transpile_study.shared.tasks import FewShotExample, Task


def _fenced(language: str, code: str) -> str:
    return f"```{language}\n{code.strip()}\n```"


def few_shot_messages(templates: dict[str, str], kind: str, examples: Sequence[FewShotExample]) -> list[tuple[str, str]]:
    """(question, answer) turns: each example asked as `kind` and answered in that call type's language.
    B and B-oracle examples translate the example's prepared Python, as the real calls do."""
    if kind == "C0":
        return [(user_prompt(templates, ex, kind), _fenced("cpp", ex.cpp)) for ex in examples]
    if kind == "S1":
        return [(user_prompt(templates, ex, kind), _fenced("python", ex.python)) for ex in examples]
    return [(user_prompt(templates, ex, kind, ex.python), _fenced("cpp", ex.cpp)) for ex in examples]


def extraction_name(task: Task, kind: str) -> str:
    """The function an answer must define: the Python name for S1, the C++ name otherwise (Decision 3)."""
    return task.entry_point if kind == "S1" else task.cpp_name
