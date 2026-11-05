"""Find code regions in a reasoning trace (design_doc.md §6.3, step 1)."""

import re
from dataclasses import dataclass

# Initial values; a later labeling pass on the development set tunes them.
SYMBOL_DENSITY = 0.25
MIN_INDENT = 4
MIN_RUN_LINES = 2
CODE_SYMBOLS = frozenset("{}[]()<>=+-*/%&|^~!:;\\_#@$")
PYTHON_KEYWORDS = (
    "def", "class", "if", "elif", "else", "for", "while", "try", "except",
    "finally", "with", "async", "match", "case",
)  # fmt: skip

_KEYWORD_COLON = re.compile(r"\s*(?:" + "|".join(PYTHON_KEYWORDS) + r")\b.*:\s*$")
_THINK_TAG = re.compile(r"</?think>")
_FENCE = re.compile(r"^\s*(`{3,}|~{3,})\s*(\S*)")
_LIST_ITEM = re.compile(r"\s*(?:[-*+]|\d+[.)])\s+\S")  # labeling guide: a Markdown list item is prose


@dataclass(frozen=True)
class Region:
    start_line: int
    end_line: int
    text: str
    fence: (
        str | None
    )  # fence tag ("" when untagged); None for an unfenced run of code-like lines


def is_code_like(line: str) -> bool:
    stripped = line.strip()
    if not stripped or _LIST_ITEM.match(line):
        return False
    if len(line) - len(line.lstrip(" ")) >= MIN_INDENT:
        return True
    if stripped[-1] in ";{}":
        return True
    if _KEYWORD_COLON.match(line):
        return True
    compact = "".join(stripped.split())
    return sum(c in CODE_SYMBOLS for c in compact) / len(compact) >= SYMBOL_DENSITY


def find_regions(reasoning: str) -> list[Region]:
    """Fenced blocks first, then unfenced runs from the remaining lines.

    Line numbers are 1-based within the text after `<think>` tags are removed.
    """
    lines = _THINK_TAG.sub("", reasoning).split("\n")
    regions: list[Region] = []
    in_fence = [False] * len(lines)
    i = 0
    while i < len(lines):
        m = _FENCE.match(lines[i])
        if not m:
            i += 1
            continue
        marker = m.group(1)
        closer = re.compile(
            r"^\s*" + re.escape(marker[0]) + "{" + str(len(marker)) + r",}\s*$"
        )
        close = next(
            (j for j in range(i + 1, len(lines)) if closer.match(lines[j])), len(lines)
        )
        for k in range(i, min(close + 1, len(lines))):
            in_fence[k] = True
        body = lines[i + 1 : close]
        if body:
            regions.append(
                Region(i + 2, i + 1 + len(body), "\n".join(body), m.group(2).lower())
            )
        i = close + 1

    run: list[int] = []

    def flush() -> None:
        if len(run) >= MIN_RUN_LINES:
            regions.append(
                Region(
                    run[0] + 1,
                    run[-1] + 1,
                    "\n".join(lines[run[0] : run[-1] + 1]),
                    None,
                )
            )
        run.clear()

    for n, line in enumerate(lines):
        if not in_fence[n] and is_code_like(line):
            run.append(n)
        else:
            flush()
    flush()
    return sorted(regions, key=lambda r: r.start_line)


def prose_lines(reasoning: str, regions: list[Region]) -> list[str]:
    """The reasoning's lines outside `regions` and outside fence markers."""
    inside = {n for r in regions for n in range(r.start_line, r.end_line + 1)}
    lines = _THINK_TAG.sub("", reasoning).split("\n")
    return [line for n, line in enumerate(lines, 1) if n not in inside and not _FENCE.match(line)]
