import json

import pytest

from transpile_study.evaluate import stage
from transpile_study.evaluate.components.inputs import EvalInput, eval_input, eval_record
from transpile_study.shared.cpp import CppOutcome, assemble, cpp_harness
from transpile_study.shared.python_tests import PythonOutcome
from transpile_study.shared.records import RunState, eval_keys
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
    keys, warns = eval_keys(state([call("S1")], [TR_OK, REF_OK]), {"t1": make_task()})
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


# ---- fix round 1 ------------------------------------------------------------------------------

K = lambda cond, config="base": ("t1", cond, config, 1)   # noqa: E731


@pytest.mark.parametrize("s1", [call("S1", truncated=True), call("S1", code=None, extraction="no_code_block")])
def test_eval_keys_emit_early_failure_keys_for_a_failed_stage1(s1):
    keys, warns = eval_keys(state([s1], [REF_OK]), {"t1": make_task()})
    assert sorted(keys, key=repr) == sorted([K("S1_python"), K("A"), K("B"), ("t1", "A_oracle", None, 1)], key=repr)
    assert warns == []


def test_a_waits_for_its_transpile_with_one_warning():
    keys, warns = eval_keys(state([call("S1"), call("B")], [REF_OK]), {"t1": make_task()})
    assert K("A") not in keys and K("B") in keys
    assert len(warns) == 1 and "transpile" in warns[0]


def test_b_waits_for_its_call_with_one_warning():
    keys, warns = eval_keys(state([call("S1")], [TR_OK, REF_OK]), {"t1": make_task()})
    assert K("B") not in keys and K("A") in keys
    assert len(warns) == 1 and "B call" in warns[0]


def test_a_oracle_waits_for_a_missing_reference_transpile_with_one_warning():
    keys, warns = eval_keys(state([call("C0"), call("BO")]), {"t1": make_task()})   # the A-oracle unit is not done
    assert sorted(keys, key=repr) == sorted([K("C0"), K("B_oracle")], key=repr)
    assert warns == ["('t1', 'A_oracle', None, 1): generation incomplete (no reference transpile); not evaluated yet"]


def test_a_oracle_is_built_from_the_reference_transpile():
    keys, _ = eval_keys(state([], [REF_OK]), {"t1": make_task()})
    assert keys == [("t1", "A_oracle", None, 1)]
    inp = eval_input(keys[0], make_task(), state([], [REF_OK]), CFG)
    assert inp.early is None and "tool::f(" in inp.tu
    assert inp.standalone == REF_OK[1]["code"] and inp.extra_flags == ("-DX",)


def test_a_oracle_rejected_reference_is_a_transpiler_rejection():
    rej = (REF_OK[0], {"status": "rejected", "reason": "unsupported", "code": None})
    inp = eval_input(("t1", "A_oracle", None, 1), make_task(), state([], [rej]), CFG)
    assert inp.early == ("transpiler_rejection", "unsupported")


def test_b_oracle_uses_the_bo_code_with_the_plain_harness():
    t = make_task()
    inp = eval_input(K("B_oracle"), t, state([call("BO", code="int f(int x) { return 2; }")]), CFG)
    assert inp.tu == assemble("int f(int x) { return 2; }", cpp_harness(t.cpp_prompt, t.cpp_tests))
    assert inp.extra_flags == () and inp.standalone is None and inp.early is None


def test_b_oracle_truncated_call_is_early():
    inp = eval_input(K("B_oracle"), make_task(), state([call("BO", truncated=True)]), CFG)
    assert inp.early == ("truncation", None)


def test_adapter_error_is_a_compile_error():
    tr = (TR_OK[0], {"status": "ok", "code": "inline int f(int x, int y) {\nreturn x;\n}\n"})   # harness takes one
    inp = eval_input(K("A"), make_task(), state([call("S1")], [tr]), CFG)
    assert inp.early == ("compile_error", "adapter:arity_mismatch") and inp.tu is None


def test_adapter_diagnostic_off_means_no_standalone():
    cfg = {**CFG, "cpp": {**CFG["cpp"], "adapter_diagnostic": False}}
    inp = eval_input(K("A"), make_task(), state([call("S1")], [TR_OK]), cfg)
    assert inp.standalone is None and inp.tu is not None and inp.extra_flags == ("-DX",)


def test_eval_record_for_a_cpp_outcome():
    import hashlib
    inp = EvalInput(None, "tu text", "sa", None, ())
    out = CppOutcome("sanitizer_error", "asan", 1.5, 0.25, 3, True, "log")
    rec = eval_record(K("A"), inp, out, "start")
    assert (rec["outcome"], rec["detail"], rec["compile_s"], rec["test_s"], rec["warnings"],
            rec["standalone_compiles"], rec["log"]) == ("sanitizer_error", "asan", 1.5, 0.25, 3, True, "log")
    assert rec["tu_sha256"] == hashlib.sha256(b"tu text").hexdigest()
    assert rec["started_at"] == "start" and rec["finished_at"] and rec["redo"] is False
    assert (rec["task_id"], rec["condition"], rec["config"], rec["run"]) == K("A")


def test_eval_record_for_an_early_input_has_no_measurements():
    rec = eval_record(K("A"), EvalInput(("extraction", "no_code_block"), None, None, None, ()), None, "s")
    assert (rec["outcome"], rec["detail"]) == ("extraction", "no_code_block")
    assert rec["compile_s"] is None and rec["test_s"] is None and rec["tu_sha256"] is None


def _two_task_run(tmp_path, monkeypatch, fake_cpp):
    run = tmp_path / "run-1"
    run.mkdir()
    rows = [{"task_id": t, "kind": "C0", "config": "base", "run": 1, **call("C0", code=f"int f(int x) {{ /*{t}*/ }}")}
            for t in ("t1", "t2", "t3")]
    (run / "calls.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    cfgfile = tmp_path / "cfg.yaml"
    cfgfile.write_text(json.dumps(CFG))
    tasks = [Task(**{**make_task().__dict__, "task_id": t}) for t in ("t1", "t2", "t3")]
    monkeypatch.setattr(stage, "load_selected_tasks", lambda p: tasks)
    monkeypatch.setattr(stage, "evaluate_cpp", fake_cpp)
    return run, cfgfile


PASS = CppOutcome("pass", None, 1.0, 0.1, 0, None, "")


def test_a_failing_key_stays_unrecorded_and_the_run_is_incomplete(tmp_path, monkeypatch, capsys):
    tried = []
    def fake(sb, cfg, tu, flags, standalone):
        tried.append(tu)
        if "/*t2*/" in tu:
            raise RuntimeError("deterministic bug")   # not a SandboxError: never retried
        return PASS
    run, cfgfile = _two_task_run(tmp_path, monkeypatch, fake)
    assert stage.evaluate_run(str(cfgfile), run, sandbox=object()) == "incomplete"
    done = {json.loads(line)["task_id"] for line in (run / "evals.jsonl").read_text().splitlines()}
    assert done == {"t1", "t3"}
    assert sum("/*t2*/" in tu for tu in tried) == 1
    assert "1 evaluations failed" in capsys.readouterr().out


def test_a_transient_sandbox_error_is_retried_and_recorded(tmp_path, monkeypatch):
    from transpile_study.shared.sandbox import runner
    from transpile_study.shared.sandbox.runner import SandboxError
    monkeypatch.setattr(runner.time, "sleep", lambda s: None)
    errors = [SandboxError("container failed to start")]
    def fake(sb, cfg, tu, flags, standalone):
        if "/*t2*/" in tu and errors:
            raise errors.pop()
        return PASS
    run, cfgfile = _two_task_run(tmp_path, monkeypatch, fake)
    assert stage.evaluate_run(str(cfgfile), run, sandbox=object()) == "finished"
    recs = [json.loads(line) for line in (run / "evals.jsonl").read_text().splitlines()]
    assert sorted(r["task_id"] for r in recs) == ["t1", "t2", "t3"] and {r["outcome"] for r in recs} == {"pass"}


def test_a_persistent_sandbox_error_leaves_the_run_incomplete(tmp_path, monkeypatch):
    from transpile_study.shared.sandbox import runner
    from transpile_study.shared.sandbox.runner import SandboxError
    monkeypatch.setattr(runner.time, "sleep", lambda s: None)
    tried = []
    def fake(sb, cfg, tu, flags, standalone):
        tried.append(tu)
        if "/*t2*/" in tu:
            raise SandboxError("docker down")
        return PASS
    run, cfgfile = _two_task_run(tmp_path, monkeypatch, fake)
    assert stage.evaluate_run(str(cfgfile), run, sandbox=object()) == "incomplete"
    assert sum("/*t2*/" in tu for tu in tried) == 3


def test_study_evaluate_exits_nonzero_when_incomplete(tmp_path, monkeypatch):
    import sys

    from transpile_study import cli
    monkeypatch.chdir(tmp_path)
    from transpile_study.shared.control import Incomplete
    monkeypatch.setattr(stage, "evaluate_run", lambda *a: Incomplete(2))
    monkeypatch.setattr(sys, "argv", ["study", "evaluate", "--path", "runs/debug-x/run-1"])
    with pytest.raises(SystemExit, match="evaluate incomplete: 2 evaluations failed") as e:
        cli.main()
    assert e.value.code != 0


def test_stop_flag_stops_after_the_first_item(tmp_path, monkeypatch):
    from transpile_study.shared.control import StopFlag
    flag = StopFlag()

    def fake(sb, cfg, tu, flags, standalone):
        flag.set()
        return CppOutcome("pass", None, 1.0, 0.1, 0, None, "")
    run, cfgfile = _two_task_run(tmp_path, monkeypatch, fake)
    assert stage.evaluate_run(str(cfgfile), run, stop=flag, sandbox=object()) == "stopped"
    assert len((run / "evals.jsonl").read_text().splitlines()) == 1


def test_archive_names_do_not_collide(tmp_path, monkeypatch):
    class Frozen:
        @staticmethod
        def now():
            import datetime
            return datetime.datetime(2026, 1, 1, 12, 0, 0, 5)
    monkeypatch.setattr(stage, "datetime", Frozen)
    for _ in range(2):
        (tmp_path / "evals.jsonl").write_text("x\n")
        stage.archive_evals(tmp_path)
    assert len(list(tmp_path.glob("evals.*.jsonl"))) == 2


FSIZE_LOG = "g++: internal compiler error: File size limit exceeded signal terminated program cc1plus\n"


def test_redo_harness_errors_appends_only_keys_that_failed_on_one(tmp_path, monkeypatch):
    # the main run's 16 MB RLIMIT_FSIZE killed cc1plus (report/notes.md, "Harness error: file size limit");
    # only those keys are evaluated again, appended to the run's own evals.jsonl, nothing archived
    tried = []
    run, cfgfile = _two_task_run(tmp_path, monkeypatch, lambda sb, cfg, tu, flags, standalone: tried.append(tu) or PASS)
    old = [{"task_id": "t1", "condition": "C0", "config": "base", "run": 1, "outcome": "compile_error", "log": FSIZE_LOG},
           {"task_id": "t2", "condition": "C0", "config": "base", "run": 1, "outcome": "compile_error", "log": "error: x"},
           {"task_id": "t3", "condition": "C0", "config": "base", "run": 1, "outcome": "pass", "log": ""}]
    (run / "evals.jsonl").write_text("".join(json.dumps(r) + "\n" for r in old))
    assert stage.evaluate_run(str(cfgfile), run, sandbox=object(), harness_errors_only=True) == "finished"
    assert len(tried) == 1 and "/*t1*/" in tried[0]
    assert not list(run.glob("evals.*.jsonl"))
    recs = [json.loads(line) for line in (run / "evals.jsonl").read_text().splitlines()]
    assert recs[:3] == old and len(recs) == 4
    assert (recs[3]["task_id"], recs[3]["outcome"], recs[3]["redo"]) == ("t1", "pass", True)
    assert stage.evaluate_run(str(cfgfile), run, sandbox=object(), harness_errors_only=True) == "finished"
    assert len(tried) == 1
