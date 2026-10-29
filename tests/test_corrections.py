from collections import Counter
from dataclasses import replace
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


def test_missing_typing_names_are_imported_in_prompt_and_reference():
    prompt = "from typing import List, Dict, Tuple\n\ndef f(xs: List[Union[int, str]]) -> Optional[int]:\n    pass"
    reference = "from typing import List, Dict, Tuple\n\ndef f(xs: List[Union[int, str]]) -> Optional[int]:\n    return None"
    t = Task("mbpp_3_f", "mbpp", "f", "long f(long x) {\n", "long f(long x)", "}\n", prompt, reference, "", "f")
    fixed, changes = correct_task(t)
    assert fixed.python_prompt.splitlines()[0] == "from typing import List, Dict, Tuple, Optional, Union"
    assert fixed.reference_python.splitlines()[0] == "from typing import List, Dict, Tuple, Optional, Union"
    assert fixed.python_prompt.splitlines()[1:] == prompt.splitlines()[1:]
    assert [(c.field, c.kind, c.line) for c in changes] == [("python_prompt", "typing_import", 1)] * 2 + [
        ("reference_python", "typing_import", 1)] * 2
    assert correct_task(fixed) == (fixed, [])


def test_typing_imports_also_fix_the_corrected_reference():
    corrected = "from typing import List, Dict, Tuple\n\ndef f(xs: List[Union[int, str]]) -> int:\n    return 0"
    fixed, changes = correct_task(replace(task(), reference_python=None, reference_python_corrected=corrected))
    assert fixed.reference_python_corrected.splitlines()[0] == "from typing import List, Dict, Tuple, Union"
    assert [c.field for c in changes if c.kind == "typing_import"] == ["reference_python_corrected"]


def test_typing_import_line_is_added_when_there_is_none():
    fixed, changes = correct_task(replace(task(), python_prompt="def f(x: Any) -> int:\n    pass", reference_python=None))
    assert fixed.python_prompt == "from typing import Any\ndef f(x: Any) -> int:\n    pass"
    assert fixed.reference_python is None
    assert [(c.line, c.before, c.after) for c in changes if c.kind == "typing_import"] == [
        (1, "", "from typing import Any")]


@pytest.mark.skipif(not (RAW / "multipl-e").exists(), reason="run `study fetch` first")
def test_corrections_on_fetched_data():
    changes = [c for t in load_tasks(RAW) for c in correct_task(t)[1]]
    kinds = Counter(c.kind for c in changes)
    assert (kinds["cppthon_prose"], kinds["cppthon_url"], kinds["global_reference"]) == (123, 16, 558)
    assert len({c.task_id for c in changes if c.kind.startswith("cppthon")}) == 133
    typing_fields = Counter(c.field for c in changes if c.kind == "typing_import")
    assert (typing_fields["python_prompt"], typing_fields["reference_python"]) == (36, 36)   # MBPP sanitized
    assert len({c.task_id for c in changes if c.kind == "typing_import"}) == 33
