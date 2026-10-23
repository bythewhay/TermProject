from collections import Counter
from pathlib import Path

import pytest

from transpile_study.dataset.components.corrections import correct_task
from transpile_study.shared.tasks import Task, load_tasks

RAW = Path("data/raw")


def task(tid="mbpp_3_x", prompt="// Write a cppthon function.\nlong f(long x) {\n",
         tests="}\nint main() {\n    auto candidate = f;\n    assert(candidate(1) == 1);\n}\n"):
    return Task(tid, "mbpp", "f", prompt, "long f(long x)", tests, "", "def f(x): return x", "", "f")


def test_correct_task_records_every_change():
    fixed, changes = correct_task(task(prompt="// Write a cppthon function. https://w3resource.com/cppthon-exercises/x.php\nlong f(long x) {\n"))
    assert fixed.cpp_prompt.startswith("// Write a C++ function. https://w3resource.com/python-exercises/x.php")
    assert "    auto candidate = ::f;" in fixed.cpp_tests
    assert [(c.field, c.kind, c.line) for c in changes] == [
        ("cpp_prompt", "cppthon_prose", 1), ("cpp_prompt", "cppthon_url", 1), ("cpp_tests", "global_reference", 3)]
    assert changes[-1].before == "    auto candidate = f;" and changes[-1].after == "    auto candidate = ::f;"


def test_records_on_one_line_share_before_and_after():
    _, changes = correct_task(task(prompt="// cppthon cppthon\nlong f(long x) {\n"))
    prose = [c for c in changes if c.kind == "cppthon_prose"]
    assert len(prose) == 2
    assert {(c.before, c.after) for c in prose} == {("// cppthon cppthon", "// C++ C++")}


def test_correct_task_is_idempotent():
    once, _ = correct_task(task())
    assert correct_task(once) == (once, [])


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_corrections_on_fetched_data():
    changes = [c for t in load_tasks(RAW) for c in correct_task(t)[1]]
    kinds = Counter(c.kind for c in changes)
    assert (kinds["cppthon_prose"], kinds["cppthon_url"], kinds["global_reference"]) == (123, 16, 558)
    assert len({c.task_id for c in changes if c.kind.startswith("cppthon")}) == 133
