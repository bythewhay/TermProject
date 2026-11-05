"""Count Python fragments inside prose (exploratory; they never set has_draft, labeling guide).

A fragment that appears in the prompt is referenced. Otherwise it is new when its syntax is clearly Python,
and ambiguous when it is valid in both languages. C++ fragments and plain words are not counted.
"""

import re

from .regions import Region, prose_lines

MAX_EXAMPLES = 20

_BACKTICKS = re.compile(r"`([^`\n]+)`")
_CPP = re.compile(
    r"std::\S*|\w+->\w+|\b\w+(?:\[[^\]\n]*\])*\.(?:push_back|pop_back|emplace_back|size|length|empty|begin|end|at|substr"
    r"|c_str)\([^)\n]*\)"
)
_PYTHON_METHODS = (
    "strip|lstrip|rstrip|split|join|lower|upper|isalpha|isdigit|isalnum|isupper|islower|isspace|swapcase|startswith"
    "|endswith|items|keys|values|extend|capitalize|title"
)
_PYTHON_ONLY = [
    re.compile(r"\bdef\s+\w+\([^)\n]*\)\s*(?:->[^:\n]*)?:?"),
    re.compile(r"\[(?![^\]\n]*\.\s)[^\]\n]*\bfor\b[^\]\n]*\bin\b[^\]\n]*\]"),  # comprehension, within one sentence
    re.compile(r"\bfor\s+\w+(?:\s*,\s*\w+)*\s+in\s+[\w.]+(?:\([^)\n]*\)|\[[^\]\n]*\])?\s*:"),
    re.compile(r"\bfor\s+\w+(?:\s*,\s*\w+)*\s+in\s+range\([^)\n]*\)"),
    re.compile(r"\blambda\s+[\w, ]*:\s*\S+(?:\s*[-+*/%]\s*\S+)*"),
    re.compile(r"\b\w+(?:\[[^\]\n]*\])*\.(?:" + _PYTHON_METHODS + r")\([^)\n]*\)"),
    re.compile(r"\b(?:len|range|enumerate|zip|isinstance|sorted|print|str|list|dict|ord|chr)\([^)\n]*\)"),
    re.compile(r"(?<![\w.])(?:split|strip|lstrip|rstrip|isalpha|isdigit|isalnum|isupper|islower|swapcase)\(\)"),
    re.compile(r"\bpow\([^,)\n]+,[^,)\n]+,[^,)\n]+\)"),  # C++ pow takes two arguments
    re.compile(r"\b\w+\[\s*-[^\]\n]*\]"),  # a negative index
    re.compile(r"\b\w+\[[^\]\n'\"]*:[^\]\n'\"]*\]"),  # slice
    re.compile(r"\b\w[\w.]*\s*\*\*\s*\d+(?:\.\d+)?|\b\d+(?:\.\d+)?\s*\*\*\s*\w+"),  # a number, so not prose about **
    re.compile(r"\b\w+ is (?:not )?None\b"),
    re.compile(r"\belif\b"),
]
_AMBIGUOUS = [
    re.compile(r"^\s*[\w.\[\]]+\s*[-+*/%]?=\s*[^=\s].*[^\s.,:;]\s*$"),  # a whole-line assignment
    re.compile(r"\b\w+(?:\.\w+)+\([^)\n]*\)"),
    re.compile(r"\b(?!O\()\w+\([^)\n]*\)"),
    re.compile(r"\b\w+\[[^\]\n]+\]"),
    re.compile(r"\b\w+\s*(?:==|!=|<=|>=)\s*\w+"),
]
_CODE_SYMBOL = re.compile(r"[(\[=.:+*<>-]")


def _compact(text: str) -> str:
    return "".join(text.split())


def _blank(match: re.Match[str]) -> str:
    return " " * len(match.group(0))


def _is_python_only(fragment: str) -> bool:
    return any(p.search(fragment) for p in _PYTHON_ONLY)


def _span_is_counted(span: str) -> bool:
    """A backticked span counts if it is code and not C++: a plain word such as `result` does not."""
    return bool(_CODE_SYMBOL.search(span)) and not _CPP.search(span) and not span.rstrip().endswith(";")


def _fragments(line: str) -> list[str]:
    """Python fragments on one prose line, each once: backticked spans, then clear Python, then both-language code."""
    found = [span for span in _BACKTICKS.findall(line) if _span_is_counted(span)]
    rest = _BACKTICKS.sub(_blank, line)
    if rest.rstrip().endswith(";"):
        return found
    rest = _CPP.sub(_blank, rest)
    for pattern in [*_PYTHON_ONLY, *_AMBIGUOUS]:
        found += [" ".join(m.group(0).split()) for m in pattern.finditer(rest)]
        rest = pattern.sub(_blank, rest)
    return found


def inline_counts(reasoning: str, regions: list[Region], prompt: str) -> dict:
    prompt_code = _compact(prompt)
    referenced = new = ambiguous = 0
    examples: list[str] = []
    for line in prose_lines(reasoning, regions):
        for fragment in _fragments(line):
            if _compact(fragment) in prompt_code:
                referenced += 1
            elif _is_python_only(fragment):
                new += 1
                if fragment not in examples and len(examples) < MAX_EXAMPLES:
                    examples.append(fragment)
            else:
                ambiguous += 1
    return {"inline_referenced": referenced, "inline_new": new, "inline_ambiguous": ambiguous,
            "inline_new_examples": examples}
