"""Prompt templates (prompts/*.txt) and chat message assembly (design doc §4.8)."""

import re
from pathlib import Path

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
