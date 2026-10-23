"""Adapt a tool's generated C++ to the harness's fixed function signature."""

import re
from dataclasses import dataclass
from pathlib import Path

from transpile_study.shared.extract import _defines

CONVERT_HPP = Path("harness/adapters/convert.hpp")

_QUALIFIERS = re.compile(r"\b(?:inline|static|constexpr)\b")
_INCLUDE = re.compile(r"^\s*#\s*include\b")
_OPEN, _CLOSE = "<([", ">)]"


@dataclass(frozen=True)
class Param:
    type: str    # as written, e.g. "std::vector<int>&"
    name: str


@dataclass(frozen=True)
class Signature:
    return_type: str   # may be "auto"
    name: str
    params: list[Param]


class AdapterError(ValueError):
    """str(e) is the reason: no_definition | unparseable | arity_mismatch."""


def _split_top_level(text: str) -> list[str]:
    parts, depth, start = [], 0, 0
    for i, c in enumerate(text):
        if c in "<([{":
            depth += 1
        elif c in ">)]}":
            depth -= 1
        elif c == "," and depth == 0:
            parts.append(text[start:i])
            start = i + 1
    parts.append(text[start:])
    return [p.strip() for p in parts if p.strip()]


def _param(text: str) -> Param:
    m = re.fullmatch(r"(.*?)(\w+)", text.strip(), re.DOTALL)
    if not m or not m.group(1).strip():
        raise AdapterError("unparseable")
    return Param(m.group(1).strip(), m.group(2))


def _matching_paren(text: str, open_at: int) -> int:
    depth = 0
    for i in range(open_at, len(text)):
        if text[i] == "(":
            depth += 1
        elif text[i] == ")":
            depth -= 1
            if depth == 0:
                return i
    raise AdapterError("unparseable")


def _clean_type(text: str) -> str:
    return " ".join(_QUALIFIERS.sub(" ", text).split())


def parse_signature(text: str) -> Signature:
    """Parse "ret name(params)" (no body), splitting params at top-level commas."""
    m = re.fullmatch(r"\s*(.*?)\b(\w+)\s*\((.*)\)\s*", text, re.DOTALL)
    if not m or not _clean_type(m.group(1)):
        raise AdapterError("unparseable")
    return Signature(_clean_type(m.group(1)), m.group(2), [_param(p) for p in _split_top_level(m.group(3))])


def find_signature(code: str, name: str) -> Signature:
    """The signature of the definition of `name` in C++ `code`."""
    match = _defines(code, "cpp", name)
    if not match:
        raise AdapterError("no_definition")
    open_at = code.index("(", match.start())
    close = _matching_paren(code, open_at)
    line_start = code.rfind("\n", 0, match.start()) + 1
    ret = _clean_type(code[line_start:match.start()])
    if not ret:
        earlier = [ln for ln in code[:line_start].splitlines() if ln.strip()]
        ret = _clean_type(earlier[-1]) if earlier else ""
    if not ret:
        raise AdapterError("unparseable")
    params = [_param(p) for p in _split_top_level(code[open_at + 1:close])]
    return Signature(ret, name, params)


def value_type(t: str) -> str:
    """Drop top-level const and trailing & / &&."""
    t = t.strip()
    t = re.sub(r"\s*&{1,2}$", "", t).strip()
    t = re.sub(r"^const\b\s*", "", t)
    t = re.sub(r"\s*\bconst$", "", t)
    return t.strip()


def wrapper(harness: Signature, tool: Signature) -> str:
    if len(harness.params) != len(tool.params):
        raise AdapterError("arity_mismatch")
    # Parameters are renamed p0.. because a harness parameter can be called `string`, which would hide the
    # type. `using namespace tool;` lets the tool's own spelling of a type (HumanEval-X writes `vector<int>`
    # under its `using namespace std;`) resolve here too.
    head = ", ".join(f"{p.type} p{i}" for i, p in enumerate(harness.params))
    lines = [f"{harness.return_type} {harness.name}({head}) {{", "    using namespace tool;"]
    for i, t in enumerate(tool.params):
        if t.type.strip() == "auto":
            lines.append(f"    auto a{i} = p{i};")
        else:
            vt = value_type(t.type)
            lines.append(f"    {vt} a{i} = adapt::convert<{vt}>(p{i});")
    args = ", ".join(f"a{i}" for i in range(len(tool.params)))
    lines.append(f"    return adapt::convert<{harness.return_type}>(tool::{tool.name}({args}));")
    lines.append("}")
    return "\n".join(lines) + "\n"


def assemble_adapted(generated: str, tool_name: str, harness_signature: str, harness: str) -> str:
    tool = find_signature(generated, tool_name)
    text = wrapper(parse_signature(harness_signature), tool)
    lines = generated.splitlines()
    includes = [ln for ln in lines if _INCLUDE.match(ln)]
    rest = [ln for ln in lines if not _INCLUDE.match(ln)]
    return "".join(
        [
            "".join(ln + "\n" for ln in includes),
            "namespace tool {\n",
            "".join(ln + "\n" for ln in rest),
            "}  // namespace tool\n",
            CONVERT_HPP.read_text().rstrip("\n") + "\n",
            text,
            harness.rstrip("\n") + "\n",
        ]
    )
