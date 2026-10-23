"""The only code that changes MultiPL-E text (design doc §4.1, §4.9). Every change is recorded per task."""

import csv
import re
from collections.abc import Iterable
from dataclasses import dataclass, fields, replace
from pathlib import Path

from transpile_study.shared.tasks import Task

_CPPTHON = re.compile(r"(https?://\S+)|cppthon")
_CANDIDATE = re.compile(r"(auto candidate = )([A-Za-z_]\w*)(;)")


@dataclass(frozen=True)
class Correction:
    task_id: str
    field: str   # "cpp_prompt" | "cpp_tests"
    kind: str    # "cppthon_prose" | "cppthon_url" | "global_reference"
    line: int    # 1-based line within the field
    before: str  # the whole line before any correction (one record per occurrence;
    after: str   # records on the same line share before/after)


def _fix_prompt_line(line: str) -> tuple[str, list[str]]:
    kinds: list[str] = []

    def sub(m: re.Match) -> str:
        if m.group(1):
            url, n = re.subn("cppthon", "python", m.group(1))
            kinds.extend(["cppthon_url"] * n)
            return url
        kinds.append("cppthon_prose")
        return "C++"

    return _CPPTHON.sub(sub, line), kinds


def _fix_tests_line(line: str) -> tuple[str, list[str]]:
    fixed, n = _CANDIDATE.subn(r"\1::\2\3", line)
    return fixed, ["global_reference"] * n


def _correct_field(task_id: str, field: str, text: str, fix_line) -> tuple[str, list[Correction]]:
    out, changes = [], []
    for number, raw in enumerate(text.splitlines(keepends=True), start=1):
        body = raw.rstrip("\r\n")
        ending = raw[len(body):]
        fixed, kinds = fix_line(body)
        out.append(fixed + ending)
        changes += [Correction(task_id, field, kind, number, body, fixed) for kind in kinds]
    return "".join(out), changes


def correct_task(task: Task) -> tuple[Task, list[Correction]]:
    """"cppthon" -> "python" inside URLs, "C++" elsewhere (cpp_prompt); `auto candidate = f;` -> `::f` (cpp_tests)."""
    prompt, prompt_changes = _correct_field(task.task_id, "cpp_prompt", task.cpp_prompt, _fix_prompt_line)
    tests, test_changes = _correct_field(task.task_id, "cpp_tests", task.cpp_tests, _fix_tests_line)
    return replace(task, cpp_prompt=prompt, cpp_tests=tests), prompt_changes + test_changes


def write_corrections(corrections: Iterable[Correction], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    names = [f.name for f in fields(Correction)]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=names)
        writer.writeheader()
        for c in corrections:
            writer.writerow({n: getattr(c, n) for n in names})
