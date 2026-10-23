"""What `study evaluate` runs for each (task, condition, config, run): inputs, failure precedence, records."""
from __future__ import annotations

import hashlib
from dataclasses import dataclass

from transpile_study.shared.adapter import AdapterError, assemble_adapted
from transpile_study.shared.cpp import CppOutcome, assemble, cpp_harness
from transpile_study.shared.python_tests import PythonOutcome
from transpile_study.shared.records import RunState, needs_b, now_iso
from transpile_study.shared.tasks import Task

CONDITIONS = ("C0", "A", "B", "A_oracle", "B_oracle")
PIPELINES = ("S1_python",) + CONDITIONS   # S1_python: the stage-1 Python, tested directly


@dataclass(frozen=True)
class EvalInput:
    early: tuple[str, str | None] | None   # (failure step, detail) when it failed before compiling
    tu: str | None                         # C++ translation unit
    standalone: str | None                 # py2many output for the adapter diagnostic (A, A_oracle)
    python_code: str | None                # S1_python: raw extracted code
    extra_flags: tuple[str, ...]           # cfg["cpp"]["py2many_flags"] for A and A_oracle, else ()


def eval_keys(state: RunState, tasks: dict[str, Task]) -> tuple[list[tuple], list[str]]:
    """Every EVAL_KEY whose upstream records are complete and not yet evaluated, plus warnings naming
    the ones whose generation is incomplete."""
    wanted: list[tuple] = []
    warns: list[str] = []

    def incomplete(key: tuple, missing: str) -> None:
        warns.append(f"{key}: generation incomplete (no {missing}); not evaluated yet")

    for (task, kind, config, run), call in sorted(state.calls.items(), key=repr):
        if task not in tasks:
            continue
        if kind == "C0":
            wanted.append((task, "C0", config, run))
        elif kind == "BO":
            wanted.append((task, "B_oracle", config, run))
        elif kind == "S1":
            wanted.append((task, "S1_python", config, run))
            if not needs_b(call):
                wanted += [(task, "A", config, run), (task, "B", config, run)]
                continue
            if (task, "S1", config, run) in state.transpiles:
                wanted.append((task, "A", config, run))
            else:
                incomplete((task, "A", config, run), "transpile")
            if (task, "B", config, run) in state.calls:
                wanted.append((task, "B", config, run))
            else:
                incomplete((task, "B", config, run), "B call")
    for (task, inp, _, run) in sorted(state.transpiles, key=repr):
        if inp == "reference" and task in tasks:
            wanted.append((task, "A_oracle", None, run))
    return [k for k in wanted if k not in state.evals], warns


def _call_failure(call: dict) -> tuple[str, str | None] | None:
    if call.get("truncated"):
        return ("truncation", None)
    if call.get("extraction") != "ok":
        return ("extraction", call.get("extraction"))
    return None


def eval_input(key: tuple, task: Task, state: RunState, cfg: dict) -> EvalInput:
    task_id, condition, config, run = key
    flags = tuple(cfg["cpp"]["py2many_flags"]) if condition in ("A", "A_oracle") else ()
    harness = cpp_harness(task.cpp_prompt, task.cpp_tests)

    def early(step: str, detail: str | None) -> EvalInput:
        return EvalInput((step, detail), None, None, None, flags)

    def built(code: str) -> EvalInput:
        return EvalInput(None, assemble(code, harness), None, None, ())

    def adapted(transpile: dict) -> EvalInput:
        if transpile.get("status") != "ok":
            return early("transpiler_rejection", transpile.get("reason"))
        code = transpile["code"]
        try:
            tu = assemble_adapted(code, task.entry_point, task.cpp_signature, harness)
        except AdapterError as e:
            return early("compile_error", f"adapter:{e}")
        return EvalInput(None, tu, code if cfg["cpp"]["adapter_diagnostic"] else None, None, flags)

    if condition == "C0":
        call = state.calls[(task_id, "C0", config, run)]
        return early(*f) if (f := _call_failure(call)) else built(call["code"])
    if condition == "B_oracle":
        call = state.calls[(task_id, "BO", config, run)]
        return early(*f) if (f := _call_failure(call)) else built(call["code"])
    if condition == "A_oracle":
        return adapted(state.transpiles[(task_id, "reference", None, run)])

    s1 = state.calls[(task_id, "S1", config, run)]
    if f := _call_failure(s1):
        return early(*f)
    if condition == "S1_python":
        return EvalInput(None, None, None, s1["code"], ())
    if condition == "A":
        return adapted(state.transpiles[(task_id, "S1", config, run)])
    b = state.calls[(task_id, "B", config, run)]   # condition "B"
    return early(*f) if (f := _call_failure(b)) else built(b["code"])


def eval_record(key: tuple, inp: EvalInput, outcome: CppOutcome | PythonOutcome | None, started_at: str) -> dict:
    task_id, condition, config, run = key
    rec = {
        "task_id": task_id, "condition": condition, "config": config, "run": run,
        "outcome": None, "detail": None, "compile_s": None, "test_s": None, "warnings": None,
        "standalone_compiles": None, "tu_sha256": None, "log": None,
    }
    text = inp.tu if inp.tu is not None else inp.python_code
    if text is not None:
        rec["tu_sha256"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if inp.early:
        rec["outcome"], rec["detail"] = inp.early
    elif isinstance(outcome, PythonOutcome):
        rec["outcome"] = "pass" if outcome.passed else "timeout" if outcome.detail == "timeout" else "failed_test"
        rec["detail"], rec["test_s"], rec["log"] = outcome.detail, outcome.seconds, outcome.log
    elif isinstance(outcome, CppOutcome):
        rec.update(outcome=outcome.outcome, detail=outcome.detail, compile_s=outcome.compile_s,
                   test_s=outcome.test_s, warnings=outcome.warnings,
                   standalone_compiles=outcome.standalone_compiles, log=outcome.log)
    else:
        raise ValueError(f"{key}: no outcome and no early failure")
    rec.update(started_at=started_at, finished_at=now_iso(), redo=False)
    return rec
