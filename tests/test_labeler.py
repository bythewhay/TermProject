import csv
import json
import threading

import httpx
import pytest

from transpile_study.detect.labeler import (
    KINDS,
    make_server,
    read_rows,
    read_trace,
    save_label,
)
from transpile_study.detect.labels import LABEL_COLUMNS, PROMPT_MARKER

C0_ID = "runs%2Fp@task_a@C0@thinking@1"
B_ID = "runs%2Fp@task_b@B@thinking@1"
B_PROMPT = [{"role": "system", "content": "Be exact."},
            {"role": "user", "content": "Translate:\n```python\ndef f(): pass\n```"}]


@pytest.fixture
def sample(tmp_path):
    (tmp_path / "traces").mkdir()
    (tmp_path / "prompts").mkdir()
    (tmp_path / "traces" / f"{C0_ID}.txt").write_text("<think>c0 reasoning</think>", encoding="utf-8")
    (tmp_path / "traces" / f"{B_ID}.txt").write_text(f"<think>b reasoning</think>{PROMPT_MARKER}def f(): pass\n",
                                                     encoding="utf-8")
    (tmp_path / "prompts" / f"{B_ID}.json").write_text(json.dumps(B_PROMPT), encoding="utf-8")
    with open(tmp_path / "labels.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(LABEL_COLUMNS)
        writer.writerows([[C0_ID, "", "", ""], [B_ID, "", "", ""]])
    return tmp_path


@pytest.fixture
def client(sample):
    server = make_server(sample, 0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    with httpx.Client(base_url=f"http://127.0.0.1:{server.server_address[1]}") as c:
        yield c
    server.shutdown()
    server.server_close()


def post_label(client, **fields):
    return client.post("/api/label", content=json.dumps(fields), headers={"Content-Type": "application/json"})


def test_read_rows_keeps_the_order_of_labels_csv(sample):
    assert [r["trace_id"] for r in read_rows(sample)] == [C0_ID, B_ID]


def test_read_trace_returns_the_reasoning_and_the_full_prompt(sample):
    assert read_trace(sample, B_ID) == {"reasoning": "<think>b reasoning</think>", "prompt": B_PROMPT}


def test_read_trace_without_a_saved_prompt_has_an_empty_prompt(sample):
    assert read_trace(sample, C0_ID) == {"reasoning": "<think>c0 reasoning</think>", "prompt": []}


def test_read_trace_refuses_an_id_outside_labels_csv(sample):
    (sample / "secret.txt").write_text("x")
    with pytest.raises(KeyError):
        read_trace(sample, "../secret")


def test_save_label_changes_only_that_row(sample):
    save_label(sample, B_ID, "yes", ["draft", "quotation"], "looks new")
    rows = {r["trace_id"]: r for r in read_rows(sample)}
    assert rows[B_ID] == {"trace_id": B_ID, "has_draft": "yes", "kinds": "draft;quotation", "notes": "looks new"}
    assert rows[C0_ID] == {"trace_id": C0_ID, "has_draft": "", "kinds": "", "notes": ""}


def test_save_label_can_clear_a_label(sample):
    save_label(sample, B_ID, "yes", [], "")
    save_label(sample, B_ID, "", [], "")
    assert read_rows(sample)[1]["has_draft"] == ""


def test_save_label_keeps_notes_with_commas_and_newlines(sample):
    save_label(sample, B_ID, "no", [], 'unsure: a, "b"\nsecond line')
    assert read_rows(sample)[1]["notes"] == 'unsure: a, "b"\nsecond line'


def test_save_label_leaves_no_temporary_file(sample):
    save_label(sample, B_ID, "yes", [], "")
    assert sorted(p.name for p in sample.iterdir()) == ["labels.csv", "prompts", "traces"]


@pytest.mark.parametrize("has_draft, kinds, trace", [("maybe", [], B_ID), ("yes", ["nonsense"], B_ID),
                                                     ("yes", [], "unknown")])
def test_save_label_refuses_bad_values_and_writes_nothing(sample, has_draft, kinds, trace):
    before = (sample / "labels.csv").read_text()
    with pytest.raises((ValueError, KeyError)):
        save_label(sample, trace, has_draft, kinds, "")
    assert (sample / "labels.csv").read_text() == before


def test_kinds_are_the_labeling_guides():
    assert KINDS == ("draft", "rewrite", "quotation", "pseudocode", "inline")


def test_page_is_served(client):
    r = client.get("/")
    assert r.status_code == 200 and "text/html" in r.headers["content-type"]


def test_page_never_mentions_the_detector_verdict(client):
    assert "detections" not in client.get("/").text


def test_api_lists_rows_and_kinds(client):
    data = client.get("/api/labels").json()
    assert [r["trace_id"] for r in data["rows"]] == [C0_ID, B_ID]
    assert data["kinds"] == list(KINDS)


def test_api_returns_a_trace(client):
    data = client.get("/api/trace", params={"id": B_ID}).json()
    assert data["prompt"] == B_PROMPT


def test_api_trace_outside_labels_csv_is_not_found(client):
    assert client.get("/api/trace", params={"id": "../secret"}).status_code == 404


def test_api_saves_a_label(client, sample):
    r = post_label(client, trace_id=B_ID, has_draft="no", kinds=["inline"], notes="n")
    assert r.status_code == 200
    assert read_rows(sample)[1] == {"trace_id": B_ID, "has_draft": "no", "kinds": "inline", "notes": "n"}


def test_api_rejects_a_bad_label(client, sample):
    assert post_label(client, trace_id=B_ID, has_draft="maybe", kinds=[], notes="").status_code == 400
    assert read_rows(sample)[1]["has_draft"] == ""


def test_api_rejects_a_post_that_is_not_json(client, sample):
    body = json.dumps({"trace_id": B_ID, "has_draft": "yes", "kinds": [], "notes": ""})
    assert client.post("/api/label", content=body, headers={"Content-Type": "text/plain"}).status_code == 415
    assert read_rows(sample)[1]["has_draft"] == ""


def test_api_rejects_a_foreign_host(client, sample):
    assert client.get("/api/labels", headers={"Host": "evil.example"}).status_code == 403


def test_saved_labels_score_with_detector_eval_format(client, sample):
    post_label(client, trace_id=B_ID, has_draft="yes", kinds=["draft"], notes="")
    with open(sample / "labels.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == LABEL_COLUMNS
        assert [row["has_draft"] for row in reader] == ["", "yes"]


def test_api_serves_the_guide_beside_the_set(tmp_path):
    sample = tmp_path / "dev"
    sample.mkdir()
    (sample / "labels.csv").write_text(",".join(LABEL_COLUMNS) + "\n")
    server = make_server(sample, 0)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_address[1]}/api/guide"
    try:
        assert httpx.get(url).json() == {"text": ""}
        (tmp_path / "labeling_guide.md").write_text("the rules")
        assert httpx.get(url).json() == {"text": "the rules"}
    finally:
        server.shutdown()
        server.server_close()
