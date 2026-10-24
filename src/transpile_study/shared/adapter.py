"""Adapt a tool's generated C++ to the harness's fixed function signature."""

import re
from dataclasses import dataclass
from pathlib import Path

from transpile_study.shared.extract import _defines

CONVERT_HPP = Path("harness/adapters/convert.hpp")

_QUALIFIERS = re.compile(r"\b(?:inline|static|constexpr)\b")
_TEMPLATE = re.compile(r"\s*template\s*<")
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
    template_params: tuple[str, ...] = ()   # type names of a leading `template <typename T0, ...>`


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


def _split_template(text: str) -> tuple[tuple[str, ...] | None, str]:
    """(type names, rest) of text starting with `template <...>`; (None, text) if it does not."""
    m = _TEMPLATE.match(text)
    if not m:
        return None, text
    depth = 0
    for i in range(m.end() - 1, len(text)):
        if text[i] == "<":
            depth += 1
        elif text[i] == ">":
            depth -= 1
            if depth == 0:
                names = tuple(p.split("=")[0].split()[-1].removesuffix("...")
                              for p in _split_top_level(text[m.end():i])
                              if re.match(r"(?:typename|class)\b", p))
                return names, text[i + 1:]
    raise AdapterError("unparseable")


def find_signature(code: str, name: str) -> Signature:
    """The signature of the definition of `name` in C++ `code`. A leading `template <...>`, on the same
    line or the previous one (py2many writes one for unannotated parameters), is stripped and its type
    names kept."""
    match = _defines(code, "cpp", name)
    if not match:
        raise AdapterError("no_definition")
    open_at = code.index("(", match.start())
    close = _matching_paren(code, open_at)
    line_start = code.rfind("\n", 0, match.start()) + 1
    earlier = [ln for ln in code[:line_start].splitlines() if ln.strip()]
    template, head = _split_template(code[line_start:match.start()])
    ret = _clean_type(head)
    if not ret and earlier:   # the return type on a line of its own
        template, head = _split_template(earlier.pop())
        ret = _clean_type(head)
    if template is None and earlier:
        above, rest = _split_template(earlier[-1])
        if above is not None and not rest.strip():
            template = above
    if not ret:
        raise AdapterError("unparseable")
    params = [_param(p) for p in _split_top_level(code[open_at + 1:close])]
    return Signature(ret, name, params, template or ())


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
    # A parameter py2many left generic (`auto&` for a container it has no type for, or a template type
    # for an unannotated one) takes the harness value as it is.
    for i, t in enumerate(tool.params):
        vt = value_type(t.type)
        if vt == "auto" or vt in tool.template_params:
            lines.append(f"    auto a{i} = p{i};")
        else:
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
