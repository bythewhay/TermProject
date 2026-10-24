"""Annotate Python inputs with RightTyper, run against the task's tests.

Every Python input to a translator is normalized, annotated, then normalized again.
The RightTyper step's run time is charged to the pipelines.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass

from transpile_study.shared.normalize import normalize_python
from transpile_study.shared.records import ANNOTATION_KEY, now_iso
from transpile_study.shared.sandbox.runner import Sandbox, Step

LOG_TAIL_CHARS = 4000


@dataclass(frozen=True)
class Annotation:
    status: str                 # "annotated" | "unannotated"
    reason: str | None          # unannotated only: "import_failed" | "timeout" | "unparseable"
    code: str                   # translator input
    removed: list[str]          # normalize_python logs, both passes
    missing: int                # parameters + returns still unannotated in `code`; -1 if unparseable
    seconds: float              # the RightTyper step (charged)
    tests_exit_code: int | None
    log: str


def test_runner_script(entry_point: str, python_tests: str) -> str:
    return (
        "from solution import *\n"
        f"from solution import {entry_point}\n"
        'open("import_ok", "w").close()\n'
        "\n\n"
        f"{python_tests}\n"
        "\n\n"
        "test_check()\n"
    )


test_runner_script.__test__ = False   # not a pytest test


def count_missing_annotations(code: str) -> int:
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return -1
    missing = 0
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        a = node.args
        params = [*a.posonlyargs, *a.args, *a.kwonlyargs, *filter(None, [a.vararg, a.kwarg])]
        missing += sum(1 for p in params if p.annotation is None and p.arg not in ("self", "cls"))
        missing += node.returns is None
    return missing


def prepare_input(sandbox: Sandbox, cfg: dict, code: str, python_tests: str, entry_point: str) -> Annotation:
    normalized, removed = normalize_python(code)
    step = Step(
        "righttyper",
        ["python3", "-m", "righttyper", *cfg["righttyper"]["args"],
         "--include-files", "solution.py", "--output-files", "--overwrite", "run_tests.py"],
        cfg["sandbox"]["timeouts_s"]["righttyper"],
    )
    result = sandbox.run(
        {"solution.py": normalized, "run_tests.py": test_runner_script(entry_point, python_tests)},
        [step], collect=["solution.py", "import_ok"],
    )
    r = result.steps[0]
    log = (r.stdout + r.stderr)[-LOG_TAIL_CHARS:]

    def unannotated(reason: str) -> Annotation:
        return Annotation("unannotated", reason, normalized, removed, count_missing_annotations(normalized),
                          r.seconds, r.exit_code, log)

    if r.timed_out:
        return unannotated("timeout")
    if "import_ok" not in result.files:
        return unannotated("import_failed")
    annotated = result.files.get("solution.py", normalized)
    try:
        ast.parse(annotated)
    except SyntaxError:
        return unannotated("unparseable")
    final, removed_again = normalize_python(annotated)
    return Annotation("annotated", None, final, removed + removed_again, count_missing_annotations(final),
                      r.seconds, r.exit_code, log)


def annotation_record(key: tuple[str, str, str | None, int], a: Annotation, started_at: str,
                      finished_at: str | None = None) -> dict:
    return {**dict(zip(ANNOTATION_KEY, key)), **asdict(a), "started_at": started_at,
            "finished_at": finished_at or now_iso()}
