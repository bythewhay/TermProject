"""The only code that changes MultiPL-E text (design doc §4.1, §4.9). Every change is recorded per task."""

import ast
import csv
import re
import typing
import warnings
from collections.abc import Iterable
from dataclasses import dataclass, fields, replace
from pathlib import Path

from transpile_study.shared.tasks import Task

_CPPTHON = re.compile(r"(https?://\S+)|cppthon")
_CANDIDATE = re.compile(r"(auto candidate = )([A-Za-z_]\w*)(;)")
_TYPING_NAMES = frozenset(typing.__all__)


@dataclass(frozen=True)
class Correction:
    task_id: str
    field: str   # "cpp_prompt" | "cpp_tests" | "python_prompt" | "reference_python" | "reference_python_corrected"
    kind: str    # "cppthon_prose" | "cppthon_url" | "global_reference" | "typing_import"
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


def _missing_typing_names(source: str) -> list[str]:
    """typing names a top-level signature's annotations use but no `from ... import` brings in."""
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)  # invalid escapes in benchmark code
            tree = ast.parse(source)
    except SyntaxError:
        return []
    imported = {a.asname or a.name for n in tree.body if isinstance(n, ast.ImportFrom) for a in n.names}
    annotations = [ann for fn in tree.body if isinstance(fn, ast.FunctionDef)
                   for ann in [*(a.annotation for a in fn.args.args), fn.returns] if ann is not None]
    used = {x.id for ann in annotations for x in ast.walk(ann) if isinstance(x, ast.Name)}
    return sorted((used & _TYPING_NAMES) - imported)


def _add_typing_imports(task_id: str, field: str, text: str) -> tuple[str, list[Correction]]:
    """Append missing typing names to the first `from typing import` line, or add that line first."""
    missing = _missing_typing_names(text)
    if not missing:
        return text, []
    lines = text.splitlines(keepends=True)
    index = next((i for i, line in enumerate(lines) if line.startswith("from typing import ")), None)
    if index is None:
        before, after = "", "from typing import " + ", ".join(missing)
        lines.insert(0, after + "\n")
        index = 0
    else:
        before = lines[index].rstrip("\r\n")
        after = before + "".join(f", {name}" for name in missing)
        lines[index] = after + lines[index][len(before):]
    return "".join(lines), [Correction(task_id, field, "typing_import", index + 1, before, after) for _ in missing]


def correct_task(task: Task) -> tuple[Task, list[Correction]]:
    """"cppthon" -> "python" inside URLs, "C++" elsewhere (cpp_prompt); `auto candidate = f;` -> `::f` (cpp_tests);
    typing names a typed signature uses without importing them are imported (python_prompt, reference_python,
    reference_python_corrected)."""
    prompt, prompt_changes = _correct_field(task.task_id, "cpp_prompt", task.cpp_prompt, _fix_prompt_line)
    tests, test_changes = _correct_field(task.task_id, "cpp_tests", task.cpp_tests, _fix_tests_line)
    py_prompt, py_prompt_changes = _add_typing_imports(task.task_id, "python_prompt", task.python_prompt)
    reference, reference_changes = (_add_typing_imports(task.task_id, "reference_python", task.reference_python)
                                    if task.reference_python is not None else (None, []))
    corrected, corrected_changes = (
        _add_typing_imports(task.task_id, "reference_python_corrected", task.reference_python_corrected)
        if task.reference_python_corrected is not None else (None, []))
    fixed = replace(task, cpp_prompt=prompt, cpp_tests=tests, python_prompt=py_prompt, reference_python=reference,
                    reference_python_corrected=corrected)
    return fixed, prompt_changes + test_changes + py_prompt_changes + reference_changes + corrected_changes


def write_corrections(corrections: Iterable[Correction], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    names = [f.name for f in fields(Correction)]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=names)
        writer.writeheader()
        for c in corrections:
            writer.writerow({n: getattr(c, n) for n in names})
