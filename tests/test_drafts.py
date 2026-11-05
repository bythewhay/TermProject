import csv
import json
import math
import re
from pathlib import Path

import pytest

from transpile_study.analysis.components.python_drafts import category_table, draft_tables
from transpile_study.detect import stage
from transpile_study.detect.components.drafts import (
    QUOTE,
    REWRITE,
    detect_call,
    line_kinds,
    prompt_python,
)
from transpile_study.detect.labels import evaluate_labels, sample_for_labeling
from transpile_study.shared.records import JsonlLog

PROMPT_PY = "def add(a, b):\n    return a + b  # sum\n"


def fake_count(text):
    return len(text.split())


def user_message(py=PROMPT_PY):
    return {"role": "user", "content": f"Translate:\n```python\n{py}```\nGive C++."}


def thinking_call(kind, think, task="t1", config="c1", run=1, py=PROMPT_PY, reasoning_tokens=100):
    messages = [{"role": "system", "content": "s"}]
    messages.append(user_message(py) if kind in ("B", "BO") else {"role": "user", "content": "Write add in C++."})
    return {"task_id": task, "kind": kind, "config": config, "run": run, "thinking": True,
            "raw": f"<think>{think}</think>\n```cpp\nint x;\n```", "messages": messages,
            "reasoning_tokens": reasoning_tokens}


def test_thresholds():
    assert (QUOTE, REWRITE) == (0.9, 0.6)


def test_line_kinds_quotation_rewrite_new():
    draft = "def add(a, b):\n  return a + b  # comment\n\nreturn x + y\nprint(unrelated_thing_here)"
    kinds = line_kinds(draft, PROMPT_PY)
    assert kinds == ["quotation", "quotation", "rewrite", "new"]


def test_line_kinds_without_prompt_is_all_new():
    assert line_kinds("x = 1\ny = 2", None) == ["new", "new"]


def test_c0_python_fence_is_a_draft():
    call = thinking_call("C0", "Let me draft.\n```python\ndef add(a, b):\n    return a + b\n```\nNow C++.")
    out = detect_call(call, fake_count)
    assert out["has_draft"] and out["python_regions"] == 1 and out["draft_regions"] == 1
    assert out["draft_tokens"] == fake_count("def add(a, b):\n    return a + b")
    assert out["reasoning_tokens"] == 100


def test_translation_that_only_quotes_is_not_a_draft():
    call = thinking_call("B", "The input:\n```python\ndef add(a, b):\n    return a + b\n```\nSo.")
    out = detect_call(call, fake_count)
    assert out["python_regions"] == 1 and out["draft_regions"] == 0
    assert out["draft_tokens"] == 0 and out["has_draft"] is False


def test_translation_rewrite_is_a_draft():
    call = thinking_call("BO", "Try:\n```python\ndef add(x, y):\n    return x + y\n```\n")
    assert detect_call(call, fake_count)["has_draft"]


def test_cpp_regions_are_not_drafts():
    call = thinking_call("C0", "```cpp\nint add(int a, int b) { return a + b; }\n```")
    out = detect_call(call, fake_count)
    assert out["python_regions"] == 0 and not out["has_draft"]


def write_calls(path, calls):
    path.mkdir(parents=True, exist_ok=True)
    (path / "calls.jsonl").write_text("".join(json.dumps(c) + "\n" for c in calls))


DRAFT = "A draft:\n```python\nsum_all = 0\nfor v in xs:\n    sum_all += v\n```\n"
CALLS = [
    thinking_call("C0", DRAFT, task="t1"),
    thinking_call("C0", "just thinking in prose", task="t2"),
    thinking_call("B", "quote\n```python\ndef add(a, b):\n    return a + b\n```", task="t1"),
    {**thinking_call("C0", DRAFT, task="t3"), "thinking": False},
    {**thinking_call("S1", DRAFT, task="t4")},
]


@pytest.fixture
def cfg(tmp_path):
    return None


def test_detect_run_writes_resumes_and_stops(tmp_path):
    path = tmp_path / "run-1"
    write_calls(path, CALLS)
    stage.detect_run("unused.yaml", path, count_tokens=fake_count)
    recs = JsonlLog(path / "detections.jsonl").records()
    assert {(r["task_id"], r["kind"]) for r in recs} == {("t1", "C0"), ("t2", "C0"), ("t1", "B")}
    assert next(r for r in recs if (r["task_id"], r["kind"]) == ("t1", "C0"))["has_draft"]
    stage.detect_run("unused.yaml", path, count_tokens=lambda t: pytest.fail("already detected"))
    assert len(JsonlLog(path / "detections.jsonl").records()) == 3

    other = tmp_path / "run-2"
    write_calls(other, CALLS)
    flag = stage.StopFlag()
    flag.set()
    stage.detect_run("unused.yaml", other, stop=flag, count_tokens=fake_count)
    assert JsonlLog(other / "detections.jsonl").records() == []


def many_calls(n=12):
    calls = []
    for i in range(n):
        calls.append(thinking_call("C0", DRAFT if i % 3 == 0 else "prose only", task=f"t{i}"))
    return calls


def test_sample_is_deterministic_hides_detector_and_oversamples(tmp_path):
    path = tmp_path / "run-1"
    write_calls(path, many_calls())
    a, b = tmp_path / "a", tmp_path / "b"
    sample_for_labeling([path], 6, 0.5, 7, a)
    sample_for_labeling([path], 6, 0.5, 7, b)
    assert (a / "labels.csv").read_text() == (b / "labels.csv").read_text()
    rows = list(csv.DictReader(open(a / "labels.csv")))
    assert len(rows) == 6
    assert list(rows[0]) == ["trace_id", "has_draft", "kinds", "notes"]
    assert all(r["has_draft"] == r["kinds"] == r["notes"] == "" for r in rows)
    traces = sorted((a / "traces").glob("*.txt"))
    assert len(traces) == 6
    positives = sum("sum_all" in t.read_text() for t in traces)
    assert positives == 3


def test_sample_includes_prompt_python_for_translation_calls(tmp_path):
    path = tmp_path / "run-1"
    write_calls(path, [thinking_call("B", "some thought")])
    sample_for_labeling([path], 1, 0.5, 0, tmp_path / "o")
    (t,) = (tmp_path / "o" / "traces").glob("*.txt")
    text = t.read_text()
    assert "some thought" in text and "def add(a, b)" in text


def test_evaluate_labels(tmp_path):
    path = tmp_path / "run-1"
    write_calls(path, many_calls())
    stage.detect_run("unused.yaml", path, count_tokens=fake_count)
    out = tmp_path / "o"
    sample_for_labeling([path], 12, 0.5, 1, out)
    rows = list(csv.DictReader(open(out / "labels.csv")))
    truth = {}
    for r in rows:
        text = (out / "traces" / f"{r['trace_id']}.txt").read_text()
        truth[r["trace_id"]] = "sum_all" in text
    # a labeler who agrees with the detector on all but one drafted trace
    flipped = next(k for k, v in truth.items() if v)
    for r in rows:
        r["has_draft"] = "no" if r["trace_id"] == flipped else ("yes" if truth[r["trace_id"]] else "no")
    with open(out / "labels.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["trace_id", "has_draft", "kinds", "notes"])
        w.writeheader()
        w.writerows(rows)
    res = evaluate_labels(out / "labels.csv", [path])
    n_pos = sum(truth.values())
    assert res["n"] == 12
    assert res["precision"] == pytest.approx((n_pos - 1) / n_pos)
    assert res["recall"] == 1.0


def labeled(tmp_path, values):
    """A detected run and its labels.csv with has_draft set to `values`, in trace order."""
    path = tmp_path / "run-1"
    write_calls(path, many_calls(len(values)))
    stage.detect_run("unused.yaml", path, count_tokens=fake_count)
    out = tmp_path / "o"
    sample_for_labeling([path], len(values), 0.5, 1, out)
    with open(out / "labels.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    for r, value in zip(rows, values, strict=True):
        r["has_draft"] = value
    with open(out / "labels.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["trace_id", "has_draft", "kinds", "notes"])
        w.writeheader()
        w.writerows(rows)
    return out / "labels.csv", path


def test_labels_are_yes_or_no_in_any_case_and_blank_rows_are_skipped(tmp_path):
    labels, path = labeled(tmp_path, ["YES", " No ", "", "  ", "yes", "no"])
    assert evaluate_labels(labels, [path])["n"] == 4


@pytest.mark.parametrize("value", ["y", "maybe", "1", "true", "yes?"])
def test_an_unrecognised_label_is_an_error(tmp_path, value):
    labels, path = labeled(tmp_path, ["yes", value, "no"])
    with pytest.raises(ValueError, match=re.escape(f"has_draft {value!r} is not yes or no")):
        evaluate_labels(labels, [path])


def det(task, kind, run, has_draft, reasoning, draft_tokens=0, config="c1"):
    return {"task_id": task, "kind": kind, "config": config, "run": run, "python_regions": int(has_draft),
            "draft_regions": int(has_draft), "draft_tokens": draft_tokens, "reasoning_tokens": reasoning,
            "has_draft": has_draft}


def test_draft_tables(tmp_path):
    from types import SimpleNamespace
    dets = [det("t1", "C0", 1, True, 100, 25), det("t1", "C0", 2, False, 300), det("t1", "C0", 3, False, 100),
            det("t2", "C0", 1, True, 50, 5), det("t2", "C0", 2, True, 50, 5),
            det("t1", "B", 1, False, 10)]
    path = tmp_path / "run-1"
    path.mkdir()
    (path / "detections.jsonl").write_text("".join(json.dumps(d) + "\n" for d in dets))
    att = lambda task, run, passed, cond="C0": SimpleNamespace(task_id=task, condition=cond, config="c1", run=run, passed=passed)
    attempts = [att("t1", 1, True), att("t1", 2, False), att("t1", 3, True), att("t2", 1, True), att("t2", 2, True)]
    rate, within = draft_tables([path], attempts)
    h = rate[0]
    c0 = next(dict(zip(h, r)) for r in rate[1:] if r[h.index("kind")] == "C0")
    assert c0["traces"] == 5 and c0["drafted"] == 3
    assert c0["draft_rate"] == pytest.approx(0.6)
    assert c0["token_share"] == pytest.approx(35 / 600)
    assert c0["question"] == "RQ1"
    b = next(dict(zip(h, r)) for r in rate[1:] if r[h.index("kind")] == "B")
    assert b["question"] == "RQ2" and b["drafted"] == 0
    wh = within[0]
    (row,) = [dict(zip(wh, r)) for r in within[1:]]  # only t1 has both drafted and non-drafted runs
    assert (row["kind"], row["tasks"]) == ("C0", 1)
    assert row["tokens_drafted"] == 100 and row["tokens_not_drafted"] == 200
    assert row["pass_drafted"] == 1.0 and row["pass_not_drafted"] == 0.5
    assert not math.isnan(row["pass_not_drafted"])


from test_bootstrap import analysis_config, tmp_run  # noqa: E402,F401
from transpile_study.analysis.report import write_analysis  # noqa: E402


def test_analysis_summary_has_drafts_section_only_with_detections(tmp_run, tmp_path):  # noqa: F811
    cfg = analysis_config(tmp_run, tmp_path)
    write_analysis(cfg, [tmp_run], tmp_path / "plain")
    assert "Python drafts" not in (tmp_path / "plain" / "summary.md").read_text()
    recs = [det("t1", "C0", 1, True, 40, 10, config="baseline"), det("t2", "C0", 1, False, 40, config="baseline")]
    (tmp_run / "detections.jsonl").write_text("".join(json.dumps(d) + "\n" for d in recs))
    write_analysis(cfg, [tmp_run], tmp_path / "with")
    summary = (tmp_path / "with" / "summary.md").read_text()
    assert "## Python drafts" in summary and "RQ1" in summary
    assert (tmp_path / "with" / "python_drafts.csv").exists()
    assert "### Region categories and inline Python" in summary
    assert (tmp_path / "with" / "python_draft_categories.csv").exists()


def test_category_table_counts_regions_tokens_and_inline(tmp_path):
    path = tmp_path / "run-1"
    write_calls(path, [
        thinking_call("B", "```python\ndef add(a, b):\n    return a + b\n```\n", task="t1"),
        thinking_call("B", "Fixed:\n```python\ndef add(a, b):\n    return a + b + 1\n```\nThen s.lower() too.", task="t2"),
        thinking_call("B", "```python\nsum_all = 0\nfor v in xs:\n    sum_all += v\n```\nAlso x[0] here.", task="t3"),
    ])
    stage.detect_run("unused.yaml", path, count_tokens=fake_count)
    header, row = category_table([path])
    values = dict(zip(header, row))
    assert (values["kind"], values["config"], values["traces"]) == ("B", "c1", 3)
    assert (values["quotation_regions"], values["edited_copy_regions"], values["new_draft_regions"]) == (1, 1, 1)
    assert values["edited_copy_tokens"] == fake_count("def add(a, b):\n    return a + b + 1")
    assert values["new_draft_tokens"] == fake_count("sum_all = 0\nfor v in xs:\n    sum_all += v")
    assert (values["inline_new"], values["inline_ambiguous"], values["traces_with_inline_new"]) == (1, 1, 1)


def test_category_table_reads_detections_without_categories(tmp_path):
    path = tmp_path / "run-1"
    path.mkdir()
    (path / "detections.jsonl").write_text(json.dumps(det("t1", "C0", 1, True, 40, 10, config="baseline")) + "\n")
    header, row = category_table([path])
    values = dict(zip(header, row))
    assert values["traces"] == 1 and values["new_draft_regions"] == 0 and values["inline_new"] == 0


def real_translation_call(think, py=PROMPT_PY):
    """A translation call whose prompt is prompts/translate_py_cpp.txt, as the runs send it."""
    template = (Path(__file__).parents[1] / "prompts" / "translate_py_cpp.txt").read_text()
    content = template.replace("{{cpp_signature}}", "long add(long a, long b)").replace("{{python_code}}", py.strip())
    return {"task_id": "t1", "kind": "B", "config": "thinking", "run": 1, "thinking": True,
            "raw": f"<think>{think}</think>\n```cpp\nint x;\n```",
            "messages": [{"role": "system", "content": "s"}, {"role": "user", "content": content}],
            "reasoning_tokens": 100}


def test_prompt_python_is_found_in_the_real_translation_prompt():
    assert prompt_python(real_translation_call("t")) == PROMPT_PY


def test_quoting_the_real_translation_prompt_is_not_a_draft():
    call = real_translation_call(f"The input is:\n```python\n{PROMPT_PY}```\n")
    result = detect_call(call, fake_count)
    assert result["python_regions"] == 1 and result["has_draft"] is False


def test_rewriting_the_real_translation_prompt_is_a_draft():
    call = real_translation_call("Instead:\n```python\ndef add(a, b):\n    return b + a + 0\n```\n")
    assert detect_call(call, fake_count)["has_draft"] is True


def test_sample_shows_the_prompt_python_of_the_real_translation_prompt(tmp_path):
    path = tmp_path / "run-1"
    write_calls(path, [real_translation_call("some thought")])
    sample_for_labeling([path], 1, 0.5, 0, tmp_path / "o")
    (t,) = (tmp_path / "o" / "traces").glob("*.txt")
    assert "def add(a, b)" in t.read_text()


def test_sample_saves_the_full_prompt_of_every_kind(tmp_path):
    path = tmp_path / "run-1"
    b_call = real_translation_call("some thought")
    c0_call = thinking_call("C0", "other thought", task="t2")
    write_calls(path, [b_call, c0_call])
    out = tmp_path / "o"
    sample_for_labeling([path], 2, 0.5, 0, out)
    saved = {p.name.split("@")[2]: json.loads(p.read_text()) for p in (out / "prompts").glob("*.json")}
    assert saved == {"B": b_call["messages"], "C0": c0_call["messages"]}


def test_every_sampled_trace_has_a_prompt_file_of_the_same_name(tmp_path):
    path = tmp_path / "run-1"
    write_calls(path, [real_translation_call("some thought")])
    out = tmp_path / "o"
    sample_for_labeling([path], 1, 0.5, 0, out)
    assert [p.stem for p in (out / "prompts").iterdir()] == [p.stem for p in (out / "traces").iterdir()]


def test_sampling_refuses_to_overwrite_hand_labels(tmp_path):
    path = tmp_path / "run-1"
    write_calls(path, [real_translation_call("some thought")])
    out = tmp_path / "o"
    sample_for_labeling([path], 1, 0.5, 0, out)
    with open(out / "labels.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    with open(out / "labels.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerow({**rows[0], "has_draft": "yes"})
    with pytest.raises(SystemExit, match="labels"):
        sample_for_labeling([path], 1, 0.5, 0, out)
    assert "yes" in (out / "labels.csv").read_text()


def c0_call(think, prompt="// Add.\nlong add(long a, long b) {", task="t1"):
    call = thinking_call("C0", think, task=task)
    call["messages"][-1]["content"] = f"Complete this:\n```cpp\n{prompt}\n```"
    return call


def categories(out):
    return [r["category"] for r in out["regions"]]


def test_a_region_of_prompt_lines_is_a_quotation():
    out = detect_call(thinking_call("B", "In:\n```python\ndef add(a, b):\n    return a + b\n```\n"), fake_count)
    (region,) = out["regions"]
    assert region["category"] == "quotation"
    assert (region["quoted"], region["rewritten"], region["new"]) == (2, 0, 0)
    assert region["tokens"] == fake_count("def add(a, b):\n    return a + b")
    assert (region["start_line"], region["end_line"]) == (3, 4)


def test_corrected_prompt_code_is_an_edited_copy_and_a_draft():
    out = detect_call(thinking_call("B", "Fixed:\n```python\ndef add(a, b):\n    return a + b + 1\n```\n"), fake_count)
    assert categories(out) == ["edited_copy"] and out["has_draft"]
    assert out["draft_regions"] == 1


def test_python_with_no_prompt_lines_is_a_new_draft():
    out = detect_call(thinking_call("BO", "```python\nsum_all = 0\nfor v in xs:\n    sum_all += v\n```\n"), fake_count)
    assert categories(out) == ["new_draft"] and out["has_draft"]


def test_c0_python_is_a_new_draft():
    assert categories(detect_call(c0_call(DRAFT), fake_count)) == ["new_draft"]


def test_cpp_regions_get_no_category():
    assert detect_call(c0_call("```cpp\nint x = 1;\n```"), fake_count)["regions"] == []


def test_has_draft_follows_the_categories():
    out = detect_call(thinking_call("B", "```python\ndef add(a, b):\n    return a + b\n```\n"
                                         "```python\nsum_all = 0\nfor v in xs:\n    sum_all += v\n```\n"), fake_count)
    assert categories(out) == ["quotation", "new_draft"]
    assert out["python_regions"] == 2 and out["draft_regions"] == 1 and out["has_draft"]
    assert out["draft_tokens"] == out["regions"][1]["tokens"]


def test_elided_quotation_is_a_quotation():
    think = "So:\n```python\ndef add(a, b):\n    ...\n    return a + b\n    ...\n```\n"
    out = detect_call(thinking_call("BO", think), fake_count)
    assert categories(out) == ["quotation"] and not out["has_draft"]


def test_elision_does_not_excuse_a_changed_line():
    think = "```python\ndef add(a, b):\n    ...\n    return a + b + 1\n```\n"
    assert categories(detect_call(thinking_call("BO", think), fake_count)) == ["edited_copy"]


def test_a_comment_only_region_is_not_python():
    out = detect_call(c0_call("```python\n# a note\n```\n"), fake_count)
    assert out["python_regions"] == 0 and out["regions"] == [] and not out["has_draft"]


EXAMPLE_PROMPT = "// Add.\n// >>> add((1), (2))\n// (3)\n// >>> add((4), (5))\n// (9)\nlong add(long a, long b) {"


@pytest.mark.parametrize("copied", [">>> add((1), (2))\n(3)", "add((1), (2))\n(3)", "// >>> add((4), (5))\n// (9)"])
def test_c0_examples_copied_from_the_prompt_are_quotation(copied):
    out = detect_call(c0_call(f"```python\n{copied}\n```\n", EXAMPLE_PROMPT), fake_count)
    assert categories(out) == ["quotation"] and not out["has_draft"]


def test_a_c0_example_not_in_the_prompt_is_a_draft():
    out = detect_call(c0_call("```python\nadd((70), (80))\nresult = 150\n```\n", EXAMPLE_PROMPT), fake_count)
    assert categories(out) == ["new_draft"] and out["has_draft"]


def test_inline_counts_are_in_every_detection_and_do_not_set_has_draft():
    out = detect_call(c0_call("Python would use `s.isalpha()` here, then s.lower() too."), fake_count)
    assert out["inline_new"] == 2 and not out["has_draft"]
    assert out["inline_new_examples"] == ["s.isalpha()", "s.lower()"]
