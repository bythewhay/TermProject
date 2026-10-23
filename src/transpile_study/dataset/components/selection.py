"""Selection criteria that need no sandbox (design doc §4.1)."""

from dataclasses import dataclass

from transpile_study.shared.tasks import Task, type_excluded


@dataclass(frozen=True)
class Exclusion:
    task_id: str
    criterion: str  # "a" | "b" | "c" | "d" | "few_shot"
    reason: str


def screen(tasks: list[Task]) -> tuple[list[Task], list[Exclusion]]:
    """Criteria (a), (c), (d), in that order; each task is recorded once, under its first failing criterion."""
    kept, excluded = [], []
    for t in tasks:
        if not t.cpp_tests.strip():
            excluded.append(Exclusion(t.task_id, "a", "no C++ harness"))
        elif type_excluded(t.cpp_signature):
            excluded.append(Exclusion(t.task_id, "c", "signature needs std::any or std::optional"))
        elif t.reference_python is None:
            excluded.append(Exclusion(t.task_id, "d", "reference solution lacks the signature the harness calls"))
        else:
            kept.append(t)
    return kept, excluded
