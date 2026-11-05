"""Separate quoting from drafting and count draft tokens (design_doc.md §6.3, steps 3 and 4)."""

import re
from collections.abc import Callable
from difflib import SequenceMatcher

from transpile_study.shared.extract import LANGUAGE_TAGS, split_reasoning

from .classify import classify_region
from .regions import find_regions

QUOTE = 0.9  # §6.3: similarity at or above this is a quotation
REWRITE = 0.6  # initial; tuned on the development set

TRANSLATION_KINDS = ("B", "BO")
# Fences start their line: the translation prompt also says "in one ```cpp code block" in prose.
_PY_FENCE = re.compile(r"^```([^\n`]*)\n(.*?)^```[ \t]*$", re.DOTALL | re.MULTILINE)


def _strip_comment(line: str) -> str:
    quote = None
    for i, c in enumerate(line):
        if quote:
            if c == quote:
                quote = None
        elif c in "'\"":
            quote = c
        elif c == "#":
            return line[:i]
    return line


def normalize_lines(text: str) -> list[str]:
    lines = (_strip_comment(line).strip() for line in text.split("\n"))
    return [line for line in lines if line]


def prompt_python(call: dict) -> str | None:
    """The fenced Python in the last user message, or None when it has none."""
    users = [m for m in call.get("messages", []) if m.get("role") == "user"]
    if not users:
        return None
    blocks = [
        body
        for tag, body in _PY_FENCE.findall(users[-1]["content"])
        if tag.strip().lower() in LANGUAGE_TAGS["python"]
    ]
    return "\n".join(blocks) if blocks else None


def line_kinds(draft: str, prompt_python: str | None) -> list[str]:
    """Per normalized line: "quotation" | "rewrite" | "new"."""
    source = normalize_lines(prompt_python or "")
    kinds = []
    for line in normalize_lines(draft):
        best = max((SequenceMatcher(None, line, s).ratio() for s in source), default=0.0)
        kinds.append("quotation" if best >= QUOTE else "rewrite" if best >= REWRITE else "new")
    return kinds


def detect_call(call: dict, count_tokens: Callable[[str], int]) -> dict:
    think, _ = split_reasoning(call["raw"])
    regions = [r for r in find_regions(think) if classify_region(r) == "python"]
    translation = call["kind"] in TRANSLATION_KINDS
    source = prompt_python(call) if translation else None
    drafts = [
        r
        for r in regions
        if not translation or any(k != "quotation" for k in line_kinds(r.text, source))
    ]
    return {
        "python_regions": len(regions),
        "draft_regions": len(drafts),
        "draft_tokens": sum(count_tokens(r.text) for r in drafts),
        "reasoning_tokens": call.get("reasoning_tokens", 0),
        "has_draft": bool(drafts),
    }
