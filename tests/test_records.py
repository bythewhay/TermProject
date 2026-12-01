import json
import threading
from pathlib import Path

import pytest

from transpile_study.shared.records import (
    ANNOTATION_KEY, CALL_KEY, EVAL_KEY, TRANSPILE_KEY, JsonlLog, by_key, load_state, needs_b, now_iso,
    run_id_of, run_number, run_path,
)


def test_jsonl_log_is_safe_under_concurrent_appends(tmp_path):
    log = JsonlLog(tmp_path / "x.jsonl")
    threads = [threading.Thread(target=lambda i=i: [log.append({"t": i, "n": n}) for n in range(200)]) for i in range(8)]
    [t.start() for t in threads]; [t.join() for t in threads]
    assert len(log.records()) == 1600


def test_jsonl_ignores_a_torn_last_line(tmp_path):
    (tmp_path / "x.jsonl").write_text('{"a": 1}\n{"a": 2}\n{"a": ')
    with pytest.warns(UserWarning, match="torn"):
        assert JsonlLog(tmp_path / "x.jsonl").records() == [{"a": 1}, {"a": 2}]


def test_append_after_a_torn_line_starts_a_fresh_line(tmp_path):
    (tmp_path / "x.jsonl").write_text('{"a": 1}\n{"a": ')
    log = JsonlLog(tmp_path / "x.jsonl")
    with pytest.warns(UserWarning, match="truncating torn last line"):
        log.append({"a": 2})
    assert log.records() == [{"a": 1}, {"a": 2}]


@pytest.mark.parametrize("torn", [
    b'{"a": 2}',             # complete JSON, but the newline never reached the disk
    b'{"a": \n',             # newline-terminated, but the line does not parse
    b'{"t": "\xc3',          # cut inside a multi-byte character
])
def test_records_and_append_agree_on_a_torn_last_line(tmp_path, torn):
    path = tmp_path / "x.jsonl"
    path.write_bytes(b'{"a": 1}\n' + torn)
    with pytest.warns(UserWarning, match="torn"):
        assert JsonlLog(path).records() == [{"a": 1}]   # what a resume sees ...
    with pytest.warns(UserWarning, match="torn"):
        JsonlLog(path).append({"a": 3})                # ... is what the log keeps
    assert JsonlLog(path).records() == [{"a": 1}, {"a": 3}]


def test_jsonl_rejects_corruption_in_the_middle(tmp_path):
    (tmp_path / "x.jsonl").write_text('{"a": 1}\n{"a": \n{"a": 3}\n')
    with pytest.raises(ValueError):
        JsonlLog(tmp_path / "x.jsonl").records()


def test_missing_log_is_empty(tmp_path):
    assert JsonlLog(tmp_path / "nope.jsonl").records() == []


def test_run_paths():
    assert run_path("pilot-01", None) == Path("runs/pilot-01") and run_path("main", 2) == Path("runs/main/run-2")
    assert run_id_of(Path("runs/main/run-2")) == "main" and run_id_of(Path("runs/pilot-01")) == "pilot-01"
    assert run_number(Path("runs/main/run-2")) == 2 and run_number(Path("runs/pilot-01")) == 1


def test_now_iso_is_utc_with_milliseconds():
    s = now_iso()
    assert s.endswith("+00:00") and len(s.split(".")[1].split("+")[0]) == 3


def test_by_key_includes_none_in_the_tuple():
    recs = [{"task_id": "t1", "input": "reference", "config": None, "run": 1}]
    assert list(by_key(recs, ANNOTATION_KEY)) == [("t1", "reference", None, 1)]


def test_truncated_stage1_never_needs_b():
    assert not needs_b({"kind": "S1", "truncated": True, "extraction": "ok"})
    assert needs_b({"kind": "S1", "truncated": False, "extraction": "ok"})
    assert not needs_b({"kind": "S1", "truncated": False, "extraction": "none"})
    assert not needs_b({"kind": "B", "truncated": False, "extraction": "ok"})


def test_load_state_keys_every_record_type(tmp_path):
    rows = {
        "calls": {"task_id": "t1", "kind": "S1", "config": "c1", "run": 1},
        "annotations": {"task_id": "t2", "input": "reference", "config": None, "run": 1},
        "transpiles": {"task_id": "t3", "input": "S1", "config": "c2", "run": 1},
        "evals": {"task_id": "t4", "condition": "A_oracle", "config": None, "run": 1},
    }
    for name, rec in rows.items():
        (tmp_path / f"{name}.jsonl").write_text(json.dumps(rec) + "\n")
    state = load_state(tmp_path)
    assert state.calls == {("t1", "S1", "c1", 1): rows["calls"]}
    assert state.annotations == {("t2", "reference", None, 1): rows["annotations"]}
    assert state.transpiles == {("t3", "S1", "c2", 1): rows["transpiles"]}
    assert state.evals == {("t4", "A_oracle", None, 1): rows["evals"]}
    assert CALL_KEY and TRANSPILE_KEY == ANNOTATION_KEY and EVAL_KEY


def test_load_state_of_an_empty_directory_is_empty(tmp_path):
    state = load_state(tmp_path)
    assert state.calls == state.annotations == state.transpiles == state.evals == {}


def test_records_with_unicode_line_separators_survive_a_round_trip(tmp_path):
    log = JsonlLog(tmp_path / "x.jsonl")
    tricky = {"text": "a b\x85c d\x0be\x0cf\x1c"}
    log.append(tricky)
    log.append({"text": "next"})
    assert log.records() == [tricky, {"text": "next"}]


def test_a_file_size_limit_kill_is_a_harness_error_even_when_the_log_is_cut():
    from transpile_study.shared.records import failed_on_harness_error
    full = "note: here\ng++: internal compiler error: File size limit exceeded signal terminated program cc1plus\nPlease submit"
    assert failed_on_harness_error({"log": full})
    assert failed_on_harness_error({"log": "note: here\ng++: internal compiler error: "})   # head cut right there
    assert not failed_on_harness_error({"log": "g++: internal compiler error: Segmentation fault\n"})
    assert not failed_on_harness_error({"log": "main.cpp:3:1: error: expected ';'\n"})
