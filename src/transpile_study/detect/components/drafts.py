"""Separate quoting from drafting and count draft tokens (design_doc.md §6.3, steps 3 and 4)."""

import re
from collections.abc import Callable
from difflib import SequenceMatcher

from transpile_study.shared.extract import LANGUAGE_TAGS, split_reasoning

from .classify import classify_region
from .inline import inline_counts
from .regions import Region, find_regions

QUOTE = 0.9  # §6.3: similarity at or above this is a quotation
REWRITE = 0.6  # initial; tuned on the development set
ELISION = "..."  # labeling guide: a bare `...` line marks skipped code

QUOTATION, EDITED_COPY, NEW_DRAFT = "quotation", "edited_copy", "new_draft"  # per region; the last two are drafts

TRANSLATION_KINDS = ("B", "BO")
_EXAMPLE = re.compile(r"\s*//\s*>>>")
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
    return [line for line in lines if line and line != ELISION]


def _last_user_message(call: dict) -> str:
    users = [m for m in call.get("messages", []) if m.get("role") == "user"]
    return users[-1]["content"] if users else ""


def prompt_python(call: dict) -> str | None:
    """The fenced Python in the last user message, or None when it has none."""
    blocks = [
        body
        for tag, body in _PY_FENCE.findall(_last_user_message(call))
        if tag.strip().lower() in LANGUAGE_TAGS["python"]
    ]
    return "\n".join(blocks) if blocks else None


def prompt_examples(call: dict) -> str | None:
    """The comment lines from the first `// >>>` on in a C++ prompt, with and without `//` and `>>>`, or None."""
    lines = _last_user_message(call).split("\n")
    first = next((i for i, line in enumerate(lines) if _EXAMPLE.match(line)), None)
    if first is None:
        return None
    forms: list[str] = []
    for line in lines[first:]:
        if not line.lstrip().startswith("//"):
            break
        text = line.lstrip()[2:].strip()
        forms += [line.strip(), text, text.removeprefix(">>>").strip()]
    return "\n".join(forms)


def line_kinds(draft: str, prompt_python: str | None) -> list[str]:
    """Per normalized line: "quotation" | "rewrite" | "new"."""
    source = normalize_lines(prompt_python or "")
    kinds = []
    for line in normalize_lines(draft):
        best = max((SequenceMatcher(None, line, s).ratio() for s in source), default=0.0)
        kinds.append("quotation" if best >= QUOTE else "rewrite" if best >= REWRITE else "new")
    return kinds


def _category(kinds: list[str], translation: bool) -> str:
    if all(k == "quotation" for k in kinds):
        return QUOTATION
    return EDITED_COPY if translation and "quotation" in kinds else NEW_DRAFT


def _region_record(region: Region, source: str | None, translation: bool, count_tokens: Callable[[str], int]) -> dict | None:
    """One Python region; None when it holds no code (only comments or `...`)."""
    kinds = line_kinds(region.text, source)
    if not kinds:
        return None
    return {
        "start_line": region.start_line,
        "end_line": region.end_line,
        "quoted": kinds.count("quotation"),
        "rewritten": kinds.count("rewrite"),
        "new": kinds.count("new"),
        "category": _category(kinds, translation),
        "tokens": count_tokens(region.text),
    }


def detect_call(call: dict, count_tokens: Callable[[str], int]) -> dict:
    think, _ = split_reasoning(call["raw"])
    all_regions = find_regions(think)
    translation = call["kind"] in TRANSLATION_KINDS
    source = prompt_python(call) if translation else prompt_examples(call)
    records = [_region_record(r, source, translation, count_tokens) for r in all_regions if classify_region(r) == "python"]
    regions = [r for r in records if r is not None]
    drafts = [r for r in regions if r["category"] != QUOTATION]
    return {
        "python_regions": len(regions),
        "draft_regions": len(drafts),
        "draft_tokens": sum(r["tokens"] for r in drafts),
        "reasoning_tokens": call.get("reasoning_tokens", 0),
        "has_draft": bool(drafts),
        "regions": regions,
        **inline_counts(think, all_regions, _last_user_message(call)),
    }
