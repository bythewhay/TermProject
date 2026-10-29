"""The corrected solution sets in corrections/ (spec 2026-10-28-corrected-solution-sets-design.md).

A corrected set sits beside its published set and never overwrites it. Every entry must say what changed,
why, and who made the change, so an entry without a note is refused.
"""

from collections.abc import Iterable
from pathlib import Path

import yaml

from transpile_study.shared.tasks import Task


def _entries(path: Path, fields: tuple[str, ...]) -> list[dict]:
    """The entries under `tasks:`; SystemExit naming the entry when a field is missing or empty, or a task_id repeats."""
    entries = yaml.safe_load(Path(path).read_text(encoding="utf-8"))["tasks"]
    seen: set[str] = set()
    for entry in entries:
        name = entry.get("task_id") or "<no task_id>"
        missing = [f for f in fields if not str(entry.get(f) or "").strip()]
        if missing:
            raise SystemExit(f"{path}: entry {name} lacks {', '.join(missing)}")
        if name in seen:
            raise SystemExit(f"{path}: {name} appears more than once")
        seen.add(name)
    return entries


def load_reference_edits(path: Path) -> dict[str, tuple[str, str]]:
    """task_id -> (text replaced, replacement), for load_tasks."""
    return {e["task_id"]: (e["replace"], e["with"]) for e in _entries(path, ("task_id", "replace", "with", "note"))}


def entries_outside(entries: Iterable[str], tasks: Iterable[Task]) -> list[str]:
    """The entry task ids that name none of `tasks`, sorted: a typo, or a task the study excludes."""
    return sorted(set(entries) - {t.task_id for t in tasks})


def load_humaneval_x_corrected(path: Path) -> dict[str, str]:
    """task_id -> the corrected C++ solution, for `study check-harness`."""
    return {e["task_id"]: e["cpp"] for e in _entries(path, ("task_id", "cpp", "note"))}
