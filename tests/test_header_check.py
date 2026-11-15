"""`study header-check`: recompile a run's compile failures with the catch-all header first (a sensitivity
check that never touches evals.jsonl)."""
import json

from transpile_study.evaluate import header_check
from transpile_study.shared.cpp import HEADER_FIX, CppOutcome, with_header
from transpile_study.shared.tasks import Task

CFG = {"seed": 680, "cpp": {"py2many_flags": ["-DX"], "adapter_diagnostic": True},
       "sandbox": {"evaluate_workers": 1}, "dataset": {"tasks_file": "unused"}}
PASS = CppOutcome("pass", None, 1.0, 0.1, 0, None, "")


def test_with_header_puts_the_catch_all_include_first():
    assert HEADER_FIX == "#include <bits/stdc++.h>\n"
    assert with_header("int f();\n") == "#include <bits/stdc++.h>\nint f();\n"


def task(task_id):
    return Task(task_id=task_id, source="humaneval", entry_point="f", cpp_prompt="int f(int x) {\n",
                cpp_signature="int f(int x)", cpp_tests="}\nint main() { return f(1) == 1 ? 0 : 1; }\n",
                python_prompt="", reference_python=None, python_tests="def test_check(): pass", cpp_name="f")


def lines(path):
    return "".join(json.dumps(r) + "\n" for r in path)


def run_dir(tmp_path, monkeypatch, fake_cpp):
    run = tmp_path / "run-1"
    run.mkdir()
    calls = [{"task_id": t, "kind": "C0", "config": "base", "run": 1, "code": f"int f(int x) {{ /*{t}*/ }}",
              "truncated": False, "extraction": "ok"} for t in ("t1", "t2", "t3")]
    transpiles = [{"task_id": "t4", "input": "reference", "config": None, "run": 1, "status": "ok",
                   "code": "int g(int x) { return x; }\n"}]   # no f: the adapter fails before compiling
    evals = [{"task_id": "t1", "condition": "C0", "config": "base", "run": 1, "outcome": "compile_error"},
             {"task_id": "t2", "condition": "C0", "config": "base", "run": 1, "outcome": "pass"},
             {"task_id": "t3", "condition": "C0", "config": "base", "run": 1, "outcome": "failed_test"},
             {"task_id": "t4", "condition": "A_oracle", "config": None, "run": 1, "outcome": "compile_error",
              "detail": "adapter:no function"}]
    (run / "calls.jsonl").write_text(lines(calls))
    (run / "transpiles.jsonl").write_text(lines(transpiles))
    (run / "evals.jsonl").write_text(lines(evals))
    cfgfile = tmp_path / "cfg.yaml"
    cfgfile.write_text(json.dumps(CFG))
    monkeypatch.setattr(header_check, "load_selected_tasks", lambda p: [task(t) for t in ("t1", "t2", "t3", "t4")])
    monkeypatch.setattr(header_check, "evaluate_cpp", fake_cpp)
    return run, cfgfile


def test_only_compile_errors_with_a_program_are_recompiled_with_the_header_first(tmp_path, monkeypatch):
    tried = []

    def fake(sb, cfg, tu, flags, standalone):
        tried.append((tu, standalone))
        return PASS

    run, cfgfile = run_dir(tmp_path, monkeypatch, fake)
    assert header_check.header_check_run(str(cfgfile), run, sandbox=object()) == "finished"
    ((tu, standalone),) = tried
    assert tu.startswith(HEADER_FIX) and "/*t1*/" in tu and standalone is None
    (rec,) = [json.loads(line) for line in (run / "header_check.jsonl").read_text().splitlines()]
    assert (rec["task_id"], rec["condition"], rec["config"], rec["run"]) == ("t1", "C0", "base", 1)
    assert (rec["outcome"], rec["compile_s"], rec["test_s"]) == ("pass", 1.0, 0.1)
    assert json.loads((run / "evals.jsonl").read_text().splitlines()[0])["outcome"] == "compile_error"


def test_header_check_resumes_without_repeating_a_key(tmp_path, monkeypatch):
    tried = []
    run, cfgfile = run_dir(tmp_path, monkeypatch, lambda sb, cfg, tu, flags, standalone: tried.append(tu) or PASS)
    header_check.header_check_run(str(cfgfile), run, sandbox=object())
    assert header_check.header_check_run(str(cfgfile), run, sandbox=object()) == "finished"
    assert len(tried) == 1
