"""Prompt templates (prompts/*.txt), chat message assembly and call seeds (design doc §4.8, §4.5)."""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

from transpile_study.shared.tasks import FewShotExample, Task

# The language each call type answers in.
LANGUAGE = {"C0": "cpp", "S1": "python", "B": "cpp", "BO": "cpp"}

_PLACEHOLDER = re.compile(r"\{\{(\w+)\}\}")


def render(template: str, **values: str) -> str:
    """Fill {{name}} placeholders in one pass; a placeholder without a value raises KeyError."""
    return _PLACEHOLDER.sub(lambda m: values[m.group(1)], template)


def load_template(path: str | Path) -> str:
    return Path(path).read_text(encoding="utf-8").strip()


def build_messages(system: str, user: str, examples: list[tuple[str, str]] = ()) -> list[dict]:
    """System prompt, few-shot examples as prior user/assistant turns, then the real request."""
    messages = [{"role": "system", "content": system}]
    for question, answer in examples:
        messages += [{"role": "user", "content": question}, {"role": "assistant", "content": answer}]
    messages.append({"role": "user", "content": user})
    return messages


def call_seed(task_id: str, kind: str, config: str, run: int) -> int:
    """Fixed sampling seed per (task, call type, configuration, run) (§4.5)."""
    digest = hashlib.sha256(f"{task_id}|{kind}|{config}|{run}".encode()).digest()
    return int.from_bytes(digest[:4], "big") % 2**31


def user_prompt(templates: dict[str, str], task: Task | FewShotExample, kind: str, python_code: str | None = None) -> str:
    """The request for one call type; B and BO translate `python_code`."""
    if kind == "C0":
        return render(templates["direct_cpp"], cpp_prompt=task.cpp_prompt.strip())
    if kind == "S1":
        return render(templates["stage1_python"], python_prompt=task.python_prompt)
    return render(templates["translate_py_cpp"], cpp_signature=task.cpp_signature, python_code=python_code)
