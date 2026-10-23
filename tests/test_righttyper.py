import pytest

from transpile_study.shared.normalize import normalize_python
from transpile_study.shared.records import ANNOTATION_KEY
from transpile_study.shared.righttyper import (
    Annotation, annotation_record, count_missing_annotations, prepare_input, test_runner_script,
)


def test_runner_imports_the_entry_point_explicitly():   # `import *` skips names starting with "_"
    assert "from solution import _sum\n" in test_runner_script("_sum", "def test_check(): pass")


def test_runner_script_text():
    assert test_runner_script("f", "T") == (
        'from solution import *\nfrom solution import f\nopen("import_ok", "w").close()\n\n\nT\n\n\ntest_check()\n')


@pytest.mark.parametrize("code, missing", [
    ("def f(x: int, y) -> int:\n    return x", 1), ("def f(x):\n    pass", 2),
    ("def f(x: int) -> int:\n    def g(y):\n        return y\n    return g(x)", 2), ("def f(", -1),
])
def test_count_missing_annotations(code, missing):
    assert count_missing_annotations(code) == missing


def test_annotation_record_has_key_fields_and_timestamps():
    a = Annotation("annotated", None, "x = 1\n", [], 0, 1.5, 0, "")
    rec = annotation_record(("t1", "S1", "cfg", 2), a, "2026-01-01T00:00:00.000+00:00")
    assert [rec[k] for k in ANNOTATION_KEY] == ["t1", "S1", "cfg", 2]
    assert rec["status"] == "annotated" and rec["started_at"] == "2026-01-01T00:00:00.000+00:00"
    assert rec["finished_at"] > rec["started_at"]


TESTS = "def check(candidate):\n    assert candidate([1, 2]) == 3\n    assert candidate([5]) == 5\n\ndef test_check():\n    check(_sum)"


@pytest.mark.sandbox
def test_annotates_even_when_tests_fail_and_imports_underscore_names(sandbox, cfg):
    a = prepare_input(sandbox, cfg, "def _sum(xs):\n    return sum(xs) + 1\n", TESTS, "_sum")
    assert a.status == "annotated" and a.tests_exit_code == 1
    assert "def _sum(xs: list[int]) -> int:" in a.code


@pytest.mark.sandbox
def test_keeps_existing_annotations_and_annotates_helpers(sandbox, cfg):
    code = 'from typing import List\n\ndef helper(x):\n    return x\n\ndef count(lst: List[bool]) -> int:\n    """Doc."""\n    return helper(sum(lst))\n'
    tests = "def check(candidate):\n    assert candidate([True, False, True]) == 2\n\ndef test_check():\n    check(count)"
    a = prepare_input(sandbox, cfg, code, tests, "count")
    assert "lst: List[bool]" in a.code and "def helper(x: int) -> int:" in a.code
    assert '"""Doc."""' not in a.code and a.missing == 0


@pytest.mark.sandbox
def test_import_crash_passes_input_on_unannotated(sandbox, cfg):
    code = "X = 1 // 0\n\ndef f(x):\n    return x\n"   # a constant assignment survives normalization
    a = prepare_input(sandbox, cfg, code, "def test_check():\n    assert f(1) == 1", "f")
    assert (a.status, a.reason) == ("unannotated", "import_failed")
    assert a.code == normalize_python(code)[0]
