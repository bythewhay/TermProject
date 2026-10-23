"""Code extraction from LLM responses (design doc §4.9).

Rules, applied in order; each failure has a reason code:
  0. Only the visible answer (after </think>) is searched; code in the reasoning trace is never used.
  1. No fenced code block                          -> no_code_block
  2. Several blocks: the first one in the requested language (or untagged) that defines the
     target function is used; if none does         -> no_target_block
  3. A main() function in C++ output               -> extra_main
  4. Helper functions, structs and constants are kept.
  5. Target function inside a class or namespace   -> in_class_or_namespace
  6. Everything else is left exactly as generated.
"""

import re
from dataclasses import dataclass

THINK_OPEN = "<think>"
THINK_CLOSE = "</think>"

LANGUAGE_TAGS = {
    "cpp": {"cpp", "c++", "cxx", "cc"},
    "python": {"python", "py", "python3"},
}

_FENCE = re.compile(r"```([^\n`]*)\n(.*?)```", re.DOTALL)
_CPP_MAIN = re.compile(r"\bint\s+main\s*\(")


@dataclass(frozen=True)
class Extraction:
    status: str
    code: str | None = None
    n_blocks: int = 0


def split_reasoning(text: str) -> tuple[str, str]:
    """Split a raw response into (think span including tags, visible answer)."""
    close = text.find(THINK_CLOSE)
    if close >= 0:
        end = close + len(THINK_CLOSE)
        return text[:end], text[end:]
    if text.lstrip().startswith(THINK_OPEN):
        return text, ""
    return "", text


def _defines(code: str, language: str, function: str) -> re.Match | None:
    name = re.escape(function)
    if language == "python":
        return re.search(rf"^[ \t]*(?:async[ \t]+)?def[ \t]+{name}[ \t]*\(", code, re.MULTILINE)
    return re.search(rf"(?<![\w:.>]){name}\s*\([^;]*?\)[^;{{]*\{{", code, re.DOTALL)


def defines_function(code: str, language: str, function: str) -> bool:
    return bool(_defines(code, language, function))


def _cpp_brace_depth(code: str, stop: int) -> int:
    """Brace depth at `stop`, ignoring braces in comments and string/char literals."""
    depth, i = 0, 0
    while i < stop:
        c = code[i]
        if code.startswith("//", i):
            nl = code.find("\n", i)
            i = stop if nl < 0 else nl
            continue
        if code.startswith("/*", i):
            end = code.find("*/", i + 2)
            i = stop if end < 0 else end + 2
            continue
        if c in "\"'":
            i += 1
            while i < stop and code[i] != c:
                i += 2 if code[i] == "\\" else 1
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        i += 1
    return depth


def extract_code(answer: str, language: str, function: str) -> Extraction:
    """Apply rules 1-6 to the visible answer."""
    blocks = [(tag.strip().lower(), body.strip("\n")) for tag, body in _FENCE.findall(answer)]
    if not blocks:
        return Extraction("no_code_block")

    tags = LANGUAGE_TAGS[language]
    candidates = [body for tag, body in blocks if tag in tags or tag == ""]
    if len(blocks) == 1 and candidates:
        code = candidates[0]
    else:
        code = next((body for body in candidates if _defines(body, language, function)), None)
        if code is None:
            return Extraction("no_target_block", n_blocks=len(blocks))

    if language == "cpp" and _CPP_MAIN.search(code):
        return Extraction("extra_main", code, len(blocks))

    match = _defines(code, language, function)
    if match:
        if language == "cpp":
            nested = _cpp_brace_depth(code, match.start()) > 0
        else:
            nested = match.group(0)[0] in " \t"
        if nested:
            return Extraction("in_class_or_namespace", code, len(blocks))

    return Extraction("ok", code, len(blocks))


def extract_answer(raw: str, language: str, function: str) -> Extraction:
    """Rule 0, then rules 1-6: extract the target code from a raw model response."""
    _, answer = split_reasoning(raw)
    return extract_code(answer, language, function)
