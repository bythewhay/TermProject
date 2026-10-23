import json

import pytest

from transpile_study.evaluate import stage
from transpile_study.evaluate.components.inputs import EvalInput, eval_input, eval_keys, eval_record
from transpile_study.shared.cpp import CppOutcome, assemble, cpp_harness
from transpile_study.shared.python_tests import PythonOutcome
from transpile_study.shared.records import RunState
from transpile_study.shared.tasks import Task

CFG = {"seed": 680, "cpp": {"py2many_flags": ["-DX"], "adapter_diagnostic": True},
       "sandbox": {"evaluate_workers": 1}, "dataset": {"tasks_file": "unused"}}


def make_task(entry="f", cpp_name="f"):
    return Task(task_id="t1", source="humaneval", entry_point=entry, cpp_prompt="#include <string>\nint " + cpp_name + "(int x) {\n",
                cpp_signature=f"int {cpp_name}(int x)", cpp_tests="}\nint main() { return " + cpp_name + "(1) == 1 ? 0 : 1; }\n",
                python_prompt="", reference_python=None, python_tests="def test_check(): pass", cpp_name=cpp_name)


def call(kind, code="int f(int x) { return x; }", truncated=False, extraction="ok"):
    return {"kind": kind, "code": code, "truncated": truncated, "extraction": extraction}


def state(calls=(), transpiles=(), evals=()):
    return RunState(
        calls={("t1", c["kind"], c.get("config", "base"), 1): c for c in calls},
        annotations={},
        transpiles={k: v for k, v in transpiles},
        evals={k: {} for k in evals},
    )


TR_OK = (("t1", "S1", "base", 1), {"status": "ok", "code": "inline int f(int x) {\nreturn x;\n}\n"})
REF_OK = (("t1", "reference", None, 1), {"status": "ok", "code": "inline int f(int x) {\nreturn x;\n}\n"})


def test_eval_keys_cover_every_condition_once():
    s = state([call("C0"), call("S1"), call("B"), call("BO")], [TR_OK, REF_OK])
    keys, warns = eval_keys(s, {"t1": make_task()})
    assert sorted(keys, key=repr) == sorted([
        ("t1", "C0", "base", 1), ("t1", "S1_python", "base", 1), ("t1", "A", "base", 1),
        ("t1", "B", "base", 1), ("t1", "B_oracle", "base", 1), ("t1", "A_oracle", None, 1)], key=repr)
    assert warns == []


def test_eval_keys_wait_for_incomplete_generation():
    keys, warns = eval_keys(state([call("S1")], [TR_OK]), {"t1": make_task()})
    assert ("t1", "B", "base", 1) not in keys and ("t1", "A", "base", 1) in keys
    assert len(warns) == 1


def test_eval_keys_skip_evaluated():
    keys, _ = eval_keys(state([call("C0")], evals=[("t1", "C0", "base", 1)]), {"t1": make_task()})
    assert keys == []


def test_truncation_wins_over_an_extracted_answer():
    s = state([call("C0", truncated=True)])
    assert eval_input(("t1", "C0", "base", 1), make_task(), s, CFG).early == ("truncation", None)


@pytest.mark.parametrize("cond", ["A", "B"])
def test_failed_stage1_fails_both_python_pipelines_at_its_step(cond):
    s = state([call("S1", code=None, extraction="no_code_block")], [TR_OK])
    assert eval_input(("t1", cond, "base", 1), make_task(), s, CFG).early == ("extraction", "no_code_block")


def test_rejected_transpile_is_a_transpiler_rejection():
    s = state([call("S1")], [(TR_OK[0], {"status": "rejected", "reason": "failed", "code": None})])
    assert eval_input(("t1", "A", "base", 1), make_task(), s, CFG).early == ("transpiler_rejection", "failed")


def test_stage1_python_is_tested_on_the_raw_code():
    raw = "def f(x):\n    return x  \n"
    s = state([call("S1", code=raw)])
    assert eval_input(("t1", "S1_python", "base", 1), make_task(), s, CFG).python_code == raw


def test_c0_input_is_code_then_harness():
    t = make_task()
    s = state([call("C0")])
    inp = eval_input(("t1", "C0", "base", 1), t, s, CFG)
    assert inp.tu == assemble("int f(int x) { return x; }", cpp_harness(t.cpp_prompt, t.cpp_tests))
    assert inp.early is None and inp.extra_flags == ()


def test_a_input_adapts_from_the_python_name():
    t = make_task(entry="strlen", cpp_name="string_length")
    tr = (TR_OK[0], {"status": "ok", "code": "inline int strlen(int x) {\nreturn x;\n}\n"})
    inp = eval_input(("t1", "A", "base", 1), t, state([call("S1")], [tr]), CFG)
    assert "tool::strlen(" in inp.tu and "int string_length(int p0)" in inp.tu
    assert inp.standalone == tr[1]["code"] and inp.extra_flags == ("-DX",)


def test_b_checks_the_b_call_after_stage1():
    s = state([call("S1"), call("B", truncated=True)])
    assert eval_input(("t1", "B", "base", 1), make_task(), s, CFG).early == ("truncation", None)


def test_a_oracle_uses_the_reference_transpile():
    inp = eval_input(("t1", "A_oracle", None, 1), make_task(), state([], [REF_OK]), CFG)
    assert inp.early is None and inp.extra_flags == ("-DX",)


def test_eval_record_maps_python_outcomes():
    inp = EvalInput(None, None, None, "code", ())
    key = ("t1", "S1_python", "base", 1)
    assert eval_record(key, inp, PythonOutcome(True, None, 0.5, ""), "t")["outcome"] == "pass"
    assert eval_record(key, inp, PythonOutcome(False, "timeout", 9, ""), "t")["outcome"] == "timeout"
    rec = eval_record(key, inp, PythonOutcome(False, "exit_1", 1, "x"), "t")
    assert (rec["outcome"], rec["test_s"]) == ("failed_test", 1)


def test_redo_archives_the_old_evals(tmp_path, monkeypatch):
    run = tmp_path / "run-1"
    run.mkdir()
    (run / "calls.jsonl").write_text(json.dumps({"task_id": "t1", "kind": "C0", "config": "base", "run": 1,
                                                  **call("C0")}) + "\n")
    (run / "evals.jsonl").write_text('{"old": true}\n')
    cfgfile = tmp_path / "cfg.yaml"
    cfgfile.write_text(json.dumps(CFG))
    monkeypatch.setattr(stage, "load_selected_tasks", lambda p: [make_task()])
    monkeypatch.setattr(stage, "evaluate_cpp", lambda sb, cfg, tu, flags, standalone: CppOutcome("pass", None, 1.0, 0.1, 0, None, ""))
    assert stage.evaluate_run(str(cfgfile), run, redo=True, sandbox=object()) == "finished"
    archived = [p for p in run.glob("evals.*.jsonl")]
    assert len(archived) == 1 and archived[0].read_text() == '{"old": true}\n'
    recs = [json.loads(line) for line in (run / "evals.jsonl").read_text().splitlines()]
    assert len(recs) == 1 and recs[0]["redo"] is True and recs[0]["outcome"] == "pass"
    assert stage.evaluate_run(str(cfgfile), run, sandbox=object()) == "finished"
    assert len((run / "evals.jsonl").read_text().splitlines()) == 1
