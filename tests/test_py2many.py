import pytest

from transpile_study.run.components.py2many import judge, transpile
from transpile_study.shared.extract import defines_function
from transpile_study.shared.sandbox.runner import StepResult


def s(exit_code=0, timed_out=False):
    return StepResult("py2many", exit_code, timed_out, 0.2, "", "")


@pytest.mark.parametrize("output, step, expected", [
    ("inline int f(int x) {\nreturn x;\n}", s(), ("ok", None)),
    ("FAILED", s(), ("rejected", "failed")),            # py2many exits 0 when it rejects input
    (None, s(), ("rejected", "no_output")),
    ("x", s(1), ("rejected", "crash")),
    (None, s(timed_out=True), ("rejected", "timeout")),
    ("inline int g(int x) {\nreturn x;\n}", s(), ("rejected", "no_target_function")),
])
def test_judge(output, step, expected):
    assert judge(output, step, "f") == expected


@pytest.mark.sandbox
def test_transpiles_a_supported_function(sandbox, cfg):   # verified with py2many 0.9: output defines the function
    code = ("from typing import List\n\ndef has_close_elements(numbers: List[float], threshold: float) -> bool:\n"
            "    for idx, elem in enumerate(numbers):\n        for idx2, elem2 in enumerate(numbers):\n"
            "            if idx != idx2:\n                distance = abs(elem - elem2)\n"
            "                if distance < threshold:\n                    return True\n    return False\n")
    t = transpile(sandbox, cfg, code, "has_close_elements")
    assert t.status == "ok" and defines_function(t.code, "cpp", "has_close_elements")


@pytest.mark.sandbox
def test_rejects_an_unsupported_construct(sandbox, cfg):   # verified: "generator expression elts not implemented"
    code = "def f(n: int) -> int:\n    x = [i * i for i in range(n)]\n    return sum(x)\n"
    t = transpile(sandbox, cfg, code, "f")
    assert (t.status, t.reason) == ("rejected", "failed")
