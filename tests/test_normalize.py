import ast

from transpile_study.annotate.normalize import normalize_python


def _top_level_kinds(code: str) -> list[str]:
    return [type(node).__name__ for node in ast.parse(code).body]


def test_strips_docstrings_and_comments():
    source = 'def f(x: int) -> int:\n    """Add one."""\n    # increment\n    return x + 1\n'
    code, removed = normalize_python(source)
    assert code == "def f(x: int) -> int:\n    return x + 1"
    assert any("docstring" in r for r in removed)


def test_docstring_only_body_becomes_pass():
    code, _ = normalize_python('def f():\n    """Nothing here."""\n')
    assert code == "def f():\n    pass"


def test_keeps_imports_definitions_and_constants_and_drops_the_rest():
    source = (
        '"""Module docstring."""\n'
        "import math\n"
        "from typing import List\n"
        "MOD = 7\n"
        "class Pair:\n    pass\n"
        "def f(x):\n    return x % MOD\n"
        "print(f(3))\n"
        "for i in range(3):\n    f(i)\n"
        'if __name__ == "__main__":\n    f(1)\n'
    )
    code, removed = normalize_python(source)
    assert _top_level_kinds(code) == ["Import", "ImportFrom", "Assign", "ClassDef", "FunctionDef"]
    assert len(removed) == 4  # module docstring, print call, for loop, main block


def test_attribute_assignment_at_top_level_is_dropped():
    code, removed = normalize_python("import sys\nsys.x = 1\ndef f():\n    return 1\n")
    assert _top_level_kinds(code) == ["Import", "FunctionDef"]
    assert len(removed) == 1


def test_unparseable_source_is_returned_unchanged_and_logged():
    source = "def f(:\n    return 1\n"
    code, removed = normalize_python(source)
    assert code == source
    assert removed and "syntax" in removed[0].lower()
