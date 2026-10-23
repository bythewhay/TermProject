import pytest

from transpile_study.shared.python_tests import python_program, run_python_tests


def test_python_program_runs_test_check_last():
    assert python_program("def f(): pass", "def test_check(): pass").endswith("test_check()\n")


@pytest.mark.sandbox
@pytest.mark.parametrize("body, passed, detail", [
    ("    return x", True, None), ("    return x + 1", False, "exit_1"),
    ("    while True:\n        pass", False, "timeout"), ("    return (", False, "exit_1"),
])
def test_run_python_tests(sandbox, cfg, body, passed, detail):
    tests = "def check(candidate):\n    assert candidate(2) == 2\n\ndef test_check():\n    check(f)"
    o = run_python_tests(sandbox, cfg, f"def f(x):\n{body}\n", tests)
    assert (o.passed, o.detail) == (passed, detail)
