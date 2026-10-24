"""Classify a code region as python, cpp or other (design_doc.md §6.3, step 2)."""

import ast
import re
import warnings
from textwrap import dedent

import tree_sitter
import tree_sitter_cpp

from transpile_study.shared.extract import LANGUAGE_TAGS

from .regions import Region

# Initial marker lists; a later labeling pass on the development set tunes them.

_CPP_TYPES = r"(?:int|long|short|unsigned|double|float|bool|char|auto|size_t|string|void|vector<[^>\n]*>)"
PYTHON_MARKERS = [
    re.compile(r"^[ \t]*def\s+\w+\s*\(.*\)\s*(?:->.*)?:\s*$", re.MULTILINE),
    re.compile(r"\belif\b"),
    re.compile(r"^[ \t]*for\s+[\w, ()]+\s+in\s+.*:\s*$", re.MULTILINE),
    re.compile(r"\bself\."),
    re.compile(r"\b(?:True|False|None)\b"),
    re.compile(r"\b(?:and|or|not)\b"),
    re.compile(r"\[[^\]\n]*\bfor\b[^\]\n]*\bin\b[^\]\n]*\]"),  # comprehension
]
CPP_MARKERS = [
    re.compile(r";[ \t]*$", re.MULTILINE),
    re.compile(r"\bstd::"),
    re.compile(r"^[ \t]*#include\b", re.MULTILINE),
    re.compile(
        r"^[ \t]*(?:const\s+)?" + _CPP_TYPES + r"[&*]?\s+\w+\s*(?:[=;(\[]|$)",
        re.MULTILINE,
    ),
]

_CPP_PARSER = tree_sitter.Parser(tree_sitter.Language(tree_sitter_cpp.language()))


def parses_as_python(text: str) -> bool:
    source = dedent(text)
    candidates = [source]
    if source.rstrip().endswith(":"):
        candidates.append(source.rstrip() + "\n    pass")
    for candidate in candidates:
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", SyntaxWarning)
                warnings.simplefilter("ignore", DeprecationWarning)
                ast.parse(candidate)
            return True
        except (SyntaxError, ValueError, RecursionError, MemoryError):
            pass
    return False


def parses_as_cpp(text: str) -> bool:
    tree = _CPP_PARSER.parse(dedent(text).encode())
    return not tree.root_node.has_error


def _count(markers: list[re.Pattern[str]], text: str) -> int:
    return sum(len(m.findall(text)) for m in markers)


def classify_region(region: Region) -> str:
    if region.fence is not None and region.fence != "":
        if region.fence in LANGUAGE_TAGS["python"]:
            return "python"
        if region.fence in LANGUAGE_TAGS["cpp"]:
            return "cpp"
        return "other"
    py, cpp = parses_as_python(region.text), parses_as_cpp(region.text)
    if py and not cpp:
        return "python"
    if cpp and not py:
        return "cpp"
    py_markers = _count(PYTHON_MARKERS, region.text)
    cpp_markers = _count(CPP_MARKERS, region.text)
    if py_markers > cpp_markers and py:
        return "python"
    if cpp_markers > py_markers:
        return "cpp"
    return "other"
