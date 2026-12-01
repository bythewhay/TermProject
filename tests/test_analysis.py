import json
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pytest

from transpile_study.analysis.components.attempts import build_attempts, s1_python_passed
from transpile_study.analysis.components.metrics import (
    charged_seconds,
    generated_tokens,
    outcome_breakdown,
    pass_at_1,
    per_correct,
    silent_repair_rate,
    total_tokens,
    truncation_rate,
)

T0 = datetime(2026, 10, 22, 12, 0, 0, tzinfo=timezone.utc)
TASKS = {"t1": SimpleNamespace(source="humaneval"), "t2": SimpleNamespace(source="mbpp")}


def ts(sec):
    return (T0 + timedelta(seconds=sec)).isoformat(timespec="milliseconds")


def call(task, kind, start, end, prompt, reasoning, output, prompt_ms, predicted_ms, run=1, **extra):
    return {"task_id": task, "kind": kind, "config": "c1", "run": run, "prompt_tokens": prompt,
            "reasoning_tokens": reasoning, "output_tokens": output, "completion_tokens": reasoning + output,
            "prompt_ms": prompt_ms, "predicted_ms": predicted_ms, "truncated": False, "extraction": "ok",
            "started_at": ts(start), "finished_at": ts(end), **extra}


def side(task, inp, config, seconds, start, end, run=1, **extra):
    return {"task_id": task, "input": inp, "config": config, "run": run, "status": "ok", "seconds": seconds,
            "started_at": ts(start), "finished_at": ts(end), **extra}


def ev(task, condition, outcome, config="c1", compile_s=1.0, test_s=0.5, run=1, **extra):
    return {"task_id": task, "condition": condition, "config": config, "run": run, "outcome": outcome,
            "compile_s": compile_s, "test_s": test_s, **extra}


def write(path, name, records):
    path.mkdir(parents=True, exist_ok=True)
    (path / name).write_text("".join(json.dumps(r) + "\n" for r in records))


def unit_records(task, s1_tokens=(200, 30, 20)):
    p, r, o = s1_tokens
    calls = [
        call(task, "C0", 0, 3, 100, 40, 20, 1000, 2000),
        call(task, "S1", 0, 2, p, r, o, 500, 1500),
        call(task, "B", 9, 11, 300, 10, 40, 600, 1400),
        call(task, "BO", 20, 23, 150, 5, 15, 700, 1300),
    ]
    annotations = [side(task, "S1", "c1", 3.0, 2, 5), side(task, "reference", None, 6.0, 12, 18)]
    transpiles = [side(task, "S1", "c1", 4.0, 5, 9), side(task, "reference", None, 7.0, 18, 19)]
    return calls, annotations, transpiles


@pytest.fixture
def tmp_run(tmp_path):
    path = tmp_path / "run-1"
    calls, annotations, transpiles = [], [], []
    for t in ("t1", "t2"):
        c, a, tr = unit_records(t)
        calls += c
        annotations += a
        transpiles += tr
    evals = [
        ev("t1", "C0", "pass"), ev("t1", "A", "pass"), ev("t1", "B", "pass"),
        ev("t1", "A_oracle", "pass", config=None), ev("t1", "B_oracle", "failed_test"),
        ev("t1", "S1_python", "failed_test"),
        ev("t2", "C0", "compile_error"), ev("t2", "A", "compile_error"), ev("t2", "B", "failed_test"),
        ev("t2", "A_oracle", "pass", config=None), ev("t2", "B_oracle", "pass"),
        ev("t2", "S1_python", "pass"),
    ]
    write(path, "calls.jsonl", calls)
    write(path, "annotations.jsonl", annotations)
    write(path, "transpiles.jsonl", transpiles)
    write(path, "evals.jsonl", evals)
    return path


def pick(attempts, task, condition, config="c1"):
    (a,) = [x for x in attempts if (x.task_id, x.condition, x.config) == (task, condition, config)]
    return a


@pytest.fixture
def attempts(tmp_run):
    return build_attempts([tmp_run], TASKS, ["c1"])


def test_b_is_charged_stage1_plus_translation(attempts):
    b = pick(attempts, "t1", "B")
    assert b.tokens == {"input": 500, "reasoning": 40, "output": 60}
    assert total_tokens(b) == 600 and generated_tokens(b) == 100
    assert b.seconds == pytest.approx({"prefill": 1.1, "decode": 2.9, "annotation": 3.0, "transpile": 0.0,
                                       "compile": 1.0, "test": 0.5})
    assert b.calls == 2 and b.truncated_calls == 0
    assert b.passed and b.failure_step is None and b.source == "humaneval"
    assert b.wall_s == pytest.approx(7.0)   # S1 call start 0 to B finish 11, less the S1 transpile's 5 to 9


def test_a_is_charged_stage1_and_annotation_and_transpile(attempts):
    a = pick(attempts, "t1", "A")
    assert a.tokens == {"input": 200, "reasoning": 30, "output": 20}
    assert a.seconds == pytest.approx({"prefill": 0.5, "decode": 1.5, "annotation": 3.0, "transpile": 4.0,
                                       "compile": 1.0, "test": 0.5})
    assert charged_seconds(a) == pytest.approx(10.0)   # test is not charged
    assert a.wall_s == pytest.approx(9.0)   # S1 call start 0 to S1 transpile finish 9; B's call is not A's
    assert pick(attempts, "t2", "A").failure_step == "compile_error"


def test_a_oracle_costs_no_tokens_and_appears_in_every_configuration(tmp_run):
    attempts = build_attempts([tmp_run], TASKS, ["c1", "c2"])
    for config in ("c1", "c2"):
        ao = pick(attempts, "t1", "A_oracle", config)
        assert total_tokens(ao) == 0 and ao.calls == 0
        assert ao.seconds["annotation"] == 6.0 and ao.seconds["transpile"] == 7.0
        assert ao.seconds["prefill"] == ao.seconds["decode"] == 0
        assert ao.wall_s == pytest.approx(7.0)   # reference annotation 12 to reference transpile 19
    bo = pick(attempts, "t1", "B_oracle", "c1")
    assert bo.tokens == {"input": 150, "reasoning": 5, "output": 15}
    assert bo.seconds["annotation"] == 6.0 and bo.seconds["transpile"] == 0.0
    assert bo.wall_s == pytest.approx(9.0)   # BO call 3s + the shared reference annotation's own 6s
    assert not bo.passed and bo.failure_step == "failed_test"
    assert [x for x in attempts if x.condition == "B_oracle" and x.config == "c2"] == []


def make(tokens=(0, 0, 0), seconds=0.0, run=1, passed=True, calls=1, truncated=0):
    from transpile_study.analysis.components.attempts import Attempt
    return Attempt("t", "humaneval", "C0", "c1", run, passed, None if passed else "failed_test",
                   dict(zip(("input", "reasoning", "output"), tokens)),
                   {"prefill": seconds, "decode": 0.0, "annotation": 0.0, "transpile": 0.0, "compile": 0.0,
                    "test": 0.0}, None, calls, truncated)


def test_per_correct_divides_all_cost_by_solved_and_is_none_without_solves():
    rows = [make((10, 0, 0), run=1), make((30, 0, 0), run=1, passed=False), make((5, 0, 0), run=2, passed=False)]
    assert per_correct(rows, total_tokens) == {1: (40.0, 1), 2: (None, 0)}
    assert per_correct(rows, charged_seconds)[1] == (0.0, 1)


def test_pass_at_1_averages_runs():
    rows = [make(run=1), make(run=1, passed=False), make(run=2), make(run=2), make(run=2, passed=False),
            make(run=2, passed=False)]
    assert pass_at_1(rows) == pytest.approx((0.5 + 0.5) / 2)
    rows = [make(run=1), make(run=2), make(run=2, passed=False)]
    assert pass_at_1(rows) == pytest.approx((1.0 + 0.5) / 2)


def test_truncation_rate_is_share_of_calls():
    assert truncation_rate([make(calls=2, truncated=1), make(calls=2)]) == 0.25


def test_outcome_breakdown_and_silent_repair_count_failing_python_with_passing_b(attempts):
    bs = [a for a in attempts if a.condition == "B"]
    s1 = {("t1", "c1", 1): False, ("t2", "c1", 1): True}
    assert outcome_breakdown(bs, s1) == {(False, True): (1, 600), (True, False): (1, 600)}
    assert silent_repair_rate(bs, s1) == (1.0, 1)
    assert silent_repair_rate(bs, {("t2", "c1", 1): True}) == (None, 0)
    assert silent_repair_rate(bs, {("t1", "c1", 1): False, ("t2", "c1", 1): False}) == (0.5, 2)


def test_exclude_drops_tasks(tmp_run):
    attempts = build_attempts([tmp_run], TASKS, ["c1"], exclude={"t2"})
    assert {a.task_id for a in attempts} == {"t1"}
    assert len(attempts) == 5
    assert {a.task_id for a in build_attempts([tmp_run], {"t1": TASKS["t1"]}, ["c1"])} == {"t1"}


def test_redo_records_replace_outcomes_but_not_times(tmp_run):
    (tmp_run / "evals.jsonl").rename(tmp_run / "evals.20261023T120000123456.jsonl")
    write(tmp_run, "evals.jsonl", [ev("t2", "A", "pass", compile_s=9.0, test_s=9.0, redo=True)])
    attempts = build_attempts([tmp_run], TASKS, ["c1"])
    a = pick(attempts, "t2", "A")
    assert a.passed and a.failure_step is None
    assert a.seconds["compile"] == 1.0 and a.seconds["test"] == 0.5
    assert pick(attempts, "t2", "C0").failure_step == "compile_error"   # kept from the archive


def test_lower_cap_truncates_long_calls_and_drops_their_b(tmp_run):
    calls = [json.loads(line) for line in (tmp_run / "calls.jsonl").read_text().splitlines()]
    for c in calls:
        if (c["task_id"], c["kind"]) == ("t1", "S1"):
            c.update(reasoning_tokens=4900, output_tokens=100, completion_tokens=5000, predicted_ms=5000)
    write(tmp_run, "calls.jsonl", calls)
    attempts = build_attempts([tmp_run], TASKS, ["c1"], cap=4096)
    a, b = pick(attempts, "t1", "A"), pick(attempts, "t1", "B")
    for x in (a, b):
        assert not x.passed and x.failure_step == "truncation"
        assert x.tokens == {"input": 200, "reasoning": 4096, "output": 0}
        assert x.calls == 1 and x.truncated_calls == 1
        assert x.seconds["decode"] == pytest.approx(5.0 * 4096 / 5000)
        assert x.seconds["annotation"] == x.seconds["transpile"] == x.seconds["compile"] == 0
    assert pick(attempts, "t1", "C0").passed   # short calls untouched
    assert pick(attempts, "t2", "B").tokens["input"] == 500
    uncapped = build_attempts([tmp_run], TASKS, ["c1"])
    assert pick(uncapped, "t1", "B").tokens["input"] == 500 and pick(uncapped, "t1", "B").passed


def set_calls(tmp_run, task, kind, **fields):
    calls = [json.loads(line) for line in (tmp_run / "calls.jsonl").read_text().splitlines()]
    for c in calls:
        if (c["task_id"], c["kind"]) == (task, kind):
            c.update(fields)
            c["completion_tokens"] = c["reasoning_tokens"] + c["output_tokens"]
    write(tmp_run, "calls.jsonl", calls)


LONG = dict(reasoning_tokens=4900, output_tokens=100, predicted_ms=5000)


def test_cap_truncating_only_b_keeps_the_stage1_annotation(tmp_run):
    set_calls(tmp_run, "t1", "B", **LONG)
    attempts = build_attempts([tmp_run], TASKS, ["c1"], cap=4096)
    b = pick(attempts, "t1", "B")
    assert not b.passed and b.failure_step == "truncation"
    assert b.calls == 2 and b.truncated_calls == 1
    assert b.seconds["annotation"] == 3.0 and b.seconds["transpile"] == 0.0
    assert b.seconds["compile"] == b.seconds["test"] == 0.0
    assert pick(attempts, "t1", "A").passed   # S1 itself is short


def test_cap_truncating_bo_keeps_the_reference_annotation(tmp_run):
    set_calls(tmp_run, "t2", "BO", **LONG)
    bo = pick(build_attempts([tmp_run], TASKS, ["c1"], cap=4096), "t2", "B_oracle")
    assert not bo.passed and bo.failure_step == "truncation"
    assert bo.seconds["annotation"] == 6.0 and bo.seconds["compile"] == 0.0
    assert bo.tokens == {"input": 150, "reasoning": 4096, "output": 0}


def test_cap_truncating_c0(tmp_run):
    set_calls(tmp_run, "t1", "C0", **LONG)
    c0 = pick(build_attempts([tmp_run], TASKS, ["c1"], cap=4096), "t1", "C0")
    assert not c0.passed and c0.failure_step == "truncation"
    assert c0.calls == c0.truncated_calls == 1 and charged_seconds(c0) == pytest.approx(1.0 + 5.0 * 4096 / 5000)


def test_call_already_truncated_stays_truncated_under_a_lower_cap(tmp_run):
    set_calls(tmp_run, "t1", "S1", reasoning_tokens=0, output_tokens=8000, truncated=True, extraction="none")
    calls = [c for c in map(json.loads, (tmp_run / "calls.jsonl").read_text().splitlines())
             if (c["task_id"], c["kind"]) != ("t1", "B")]
    write(tmp_run, "calls.jsonl", calls)
    evals = [e for e in map(json.loads, (tmp_run / "evals.jsonl").read_text().splitlines())]
    for e in evals:
        if e["task_id"] == "t1" and e["condition"] in ("A", "B"):
            e["outcome"] = "truncation"
    write(tmp_run, "evals.jsonl", evals)
    for cap in (None, 4096):
        a = pick(build_attempts([tmp_run], TASKS, ["c1"], cap=cap), "t1", "A")
        assert a.failure_step == "truncation" and a.truncated_calls == 1
    assert a.tokens["output"] == 4096


def test_redo_times_fill_in_when_the_original_had_none(tmp_run):
    evals = [e for e in map(json.loads, (tmp_run / "evals.jsonl").read_text().splitlines())]
    for e in evals:
        if (e["task_id"], e["condition"]) == ("t2", "A"):
            e.update(compile_s=None, test_s=None)
    (tmp_run / "evals.jsonl").rename(tmp_run / "evals.20261023T120000123456.jsonl")
    write(tmp_run, "evals.20261023T120000123456.jsonl", evals)
    write(tmp_run, "evals.jsonl", [ev("t2", "A", "pass", compile_s=9.0, test_s=8.0, redo=True)])
    a = pick(build_attempts([tmp_run], TASKS, ["c1"]), "t2", "A")
    assert a.seconds["compile"] == 9.0 and a.seconds["test"] == 8.0


def test_an_original_that_failed_on_the_cppitertools_include_gives_no_times(tmp_run):
    # the main run's -I/opt/include missed cppitertools' headers, so its compile time measured only the
    # failed #include (report/notes.md, "Harness error: cppitertools include path")
    evals = [e for e in map(json.loads, (tmp_run / "evals.jsonl").read_text().splitlines())]
    for e in evals:
        if (e["task_id"], e["condition"]) == ("t2", "A"):
            e.update(outcome="compile_error", compile_s=0.02, test_s=None,
                     log="main.cpp:2:10: fatal error: cppitertools/range.hpp: No such file or directory\n")
    (tmp_run / "evals.jsonl").rename(tmp_run / "evals.20261023T120000123456.jsonl")
    write(tmp_run, "evals.20261023T120000123456.jsonl", evals)
    write(tmp_run, "evals.jsonl", [ev("t2", "A", "pass", compile_s=9.0, test_s=8.0, redo=True),
                                   ev("t2", "C0", "pass", compile_s=9.0, test_s=8.0, redo=True)])
    attempts = build_attempts([tmp_run], TASKS, ["c1"])
    a = pick(attempts, "t2", "A")
    assert a.passed and a.seconds["compile"] == 9.0 and a.seconds["test"] == 8.0
    c0 = pick(attempts, "t2", "C0")
    assert c0.passed and c0.seconds["compile"] == 1.0 and c0.seconds["test"] == 0.5   # Decision 20 otherwise


def test_an_original_killed_by_the_file_size_limit_gives_no_times(tmp_run):
    # the main run's 16 MB RLIMIT_FSIZE killed cc1plus on std::regex, so its compile time measured only
    # the compile up to the crash (report/notes.md, "Harness error: file size limit")
    evals = [e for e in map(json.loads, (tmp_run / "evals.jsonl").read_text().splitlines())]
    for e in evals:
        if (e["task_id"], e["condition"]) == ("t2", "A"):
            e.update(outcome="compile_error", compile_s=5.0, test_s=None,
                     log="g++: internal compiler error: File size limit exceeded signal terminated program cc1plus\n")
    (tmp_run / "evals.jsonl").rename(tmp_run / "evals.20261023T120000123456.jsonl")
    write(tmp_run, "evals.20261023T120000123456.jsonl", evals)
    write(tmp_run, "evals.jsonl", [ev("t2", "A", "pass", compile_s=9.0, test_s=8.0, redo=True),
                                   ev("t2", "C0", "pass", compile_s=9.0, test_s=8.0, redo=True)])
    attempts = build_attempts([tmp_run], TASKS, ["c1"])
    a = pick(attempts, "t2", "A")
    assert a.passed and a.seconds["compile"] == 9.0 and a.seconds["test"] == 8.0
    c0 = pick(attempts, "t2", "C0")
    assert c0.passed and c0.seconds["compile"] == 1.0 and c0.seconds["test"] == 0.5   # Decision 20 otherwise


def test_s1_python_passed_only_has_stage1s_that_produced_python(tmp_run):
    evals = [json.loads(line) for line in (tmp_run / "evals.jsonl").read_text().splitlines()]
    evals = [e for e in evals if e["condition"] != "S1_python"]
    evals += [ev("t1", "S1_python", "failed_test"), ev("t2", "S1_python", "pass"),
              ev("t2", "S1_python", "extraction", run=2), ev("t1", "S1_python", "timeout", run=3)]
    write(tmp_run, "evals.jsonl", evals)
    assert s1_python_passed([tmp_run], TASKS) == {("t1", "c1", 1): False, ("t2", "c1", 1): True,
                                                  ("t1", "c1", 3): False}
    assert set(s1_python_passed([tmp_run], TASKS, exclude={"t2"})) == {("t1", "c1", 1), ("t1", "c1", 3)}


def test_annotation_table_counts_inputs_still_missing_annotations(tmp_path):
    from transpile_study.analysis.components.record_tables import annotation_table
    from transpile_study.shared.records import load_state

    def ann(task, inp, config, status, missing, reason=None):
        return {"task_id": task, "input": inp, "config": config, "run": 1, "status": status, "reason": reason,
                "missing": missing}
    write(tmp_path, "annotations.jsonl", [
        ann("t1", "S1", "c1", "annotated", 0), ann("t2", "S1", "c1", "annotated", 2),
        ann("t3", "S1", "c1", "unannotated", 3, "timeout"), ann("t4", "S1", "c1", "unannotated", -1, "unparseable"),
        ann("t1", "reference", None, "annotated", 1), ann("t2", "reference", None, "annotated", 0),
    ])
    table = annotation_table([load_state(tmp_path)])
    assert table[0] == ["input", "configuration", "annotations", "annotated", "unannotated", "missing > 0",
                        "unannotated by reason"]
    assert table[1:] == [["S1", "c1", 4, 2, 2, 2, "timeout: 1; unparseable: 1"], ["reference", "-", 2, 2, 0, 1, ""]]


def test_wall_time_of_a_stage1_that_produced_no_code_is_the_s1_call(tmp_path):
    path = tmp_path / "run-1"
    write(path, "calls.jsonl", [call("t1", "S1", 0, 4, 100, 0, 10, 100, 900, extraction="no_code_block")])
    write(path, "evals.jsonl", [ev("t1", "A", "extraction"), ev("t1", "B", "extraction")])
    attempts = build_attempts([path], TASKS, ["c1"])
    assert pick(attempts, "t1", "A").wall_s == pytest.approx(4.0)
    assert pick(attempts, "t1", "B").wall_s == pytest.approx(4.0)


def test_mean_of_solved_averages_cost_over_passed_attempts_only():
    from transpile_study.analysis.components.metrics import mean_of_solved
    rows = [make((10, 0, 0), run=1), make((30, 0, 0), run=1), make((500, 0, 0), run=1, passed=False),
            make((5, 0, 0), run=2, passed=False)]
    assert mean_of_solved(rows, total_tokens) == {1: 20.0, 2: None}


def test_header_fix_takes_outcome_and_times_from_the_header_check(tmp_run):
    write(tmp_run, "header_check.jsonl", [ev("t2", "C0", "pass", compile_s=2.0, test_s=0.3)])
    assert not pick(build_attempts([tmp_run], TASKS, ["c1"]), "t2", "C0").passed
    fixed = build_attempts([tmp_run], TASKS, ["c1"], header_fix=True)
    c0 = pick(fixed, "t2", "C0")
    assert c0.passed and c0.failure_step is None
    assert (c0.seconds["compile"], c0.seconds["test"]) == (2.0, 0.3)
    assert pick(fixed, "t2", "A").failure_step == "compile_error"   # not in the header check
