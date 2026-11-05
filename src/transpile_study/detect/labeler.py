"""`study detector-label`: a local page for filling labels.csv by hand, one trace at a time.

It reads only labels.csv, traces/, prompts/ and the labeling guide, never detections.jsonl, so labeling stays blind.
"""

from __future__ import annotations

import csv
import json
import os
import threading
from collections.abc import Sequence
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from .labels import LABEL_COLUMNS, PROMPT_MARKER

KINDS = ("draft", "rewrite", "quotation", "pseudocode", "inline")  # taxonomy/detector/labeling_guide.md
DEFAULT_PORT = 8093  # the main run's server uses 8091 and `study detect` 8092
LOCAL_HOSTS = ("127.0.0.1", "localhost")
GUIDE_NAME = "labeling_guide.md"  # beside the set's directory
PAGE = Path(__file__).with_name("components") / "labeler.html"

_write_lock = threading.Lock()


def read_rows(sample_dir: Path) -> list[dict]:
    with open(Path(sample_dir) / "labels.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def read_trace(sample_dir: Path, trace_id: str) -> dict:
    """The reasoning and the full prompt (empty if none was saved). KeyError for an id not in labels.csv."""
    if trace_id not in {r["trace_id"] for r in read_rows(sample_dir)}:
        raise KeyError(trace_id)
    text = (Path(sample_dir) / "traces" / f"{trace_id}.txt").read_text(encoding="utf-8")
    prompt_path = Path(sample_dir) / "prompts" / f"{trace_id}.json"
    prompt = json.loads(prompt_path.read_text(encoding="utf-8")) if prompt_path.exists() else []
    return {"reasoning": text.partition(PROMPT_MARKER)[0], "prompt": prompt}


def read_guide(sample_dir: Path) -> str:
    path = Path(sample_dir).resolve().parent / GUIDE_NAME
    return path.read_text(encoding="utf-8") if path.exists() else ""


def save_label(sample_dir: Path, trace_id: str, has_draft: str, kinds: Sequence[str], notes: str) -> None:
    """Replace one row, atomically so a crash can't lose the labels. ValueError or KeyError writes nothing."""
    if has_draft not in ("", "yes", "no"):
        raise ValueError(f"has_draft must be yes, no or blank, not {has_draft!r}")
    if unknown := set(kinds) - set(KINDS):
        raise ValueError(f"unknown kinds: {sorted(unknown)}")
    path = Path(sample_dir) / "labels.csv"
    with _write_lock:
        rows = read_rows(sample_dir)
        row = next((r for r in rows if r["trace_id"] == trace_id), None)
        if row is None:
            raise KeyError(trace_id)
        row.update(has_draft=has_draft, kinds=";".join(k for k in KINDS if k in kinds), notes=notes)
        tmp = path.with_name(f"{path.name}.tmp")
        with open(tmp, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=LABEL_COLUMNS)
            writer.writeheader()
            writer.writerows(rows)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)


def make_server(sample_dir: Path, port: int) -> ThreadingHTTPServer:
    """Bound to this machine only. A Host check and a JSON-only POST keep other web pages from reaching it."""
    sample_dir = Path(sample_dir)

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args) -> None:
            pass

        def _send(self, status: int, body: bytes, content_type: str) -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, data: object, status: int = 200) -> None:
            self._send(status, json.dumps(data).encode("utf-8"), "application/json")

        def _local(self) -> bool:
            if urlsplit(f"//{self.headers.get('Host', '')}").hostname in LOCAL_HOSTS:
                return True
            self._json({"error": "this page only answers on this machine"}, 403)
            return False

        def do_GET(self) -> None:
            if not self._local():
                return
            url = urlsplit(self.path)
            if url.path == "/":
                self._send(200, PAGE.read_bytes(), "text/html; charset=utf-8")
            elif url.path == "/api/labels":
                self._json({"rows": read_rows(sample_dir), "kinds": list(KINDS), "name": sample_dir.name})
            elif url.path == "/api/guide":
                self._json({"text": read_guide(sample_dir)})
            elif url.path == "/api/trace":
                try:
                    self._json(read_trace(sample_dir, parse_qs(url.query).get("id", [""])[0]))
                except (KeyError, OSError):
                    self._json({"error": "no such trace"}, 404)
            else:
                self._json({"error": "not found"}, 404)

        def do_POST(self) -> None:
            if not self._local():
                return
            if urlsplit(self.path).path != "/api/label":
                self._json({"error": "not found"}, 404)
                return
            if self.headers.get("Content-Type") != "application/json":
                self._json({"error": "expected application/json"}, 415)
                return
            try:
                body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
                save_label(sample_dir, body["trace_id"], body["has_draft"], body["kinds"], body["notes"])
            except (KeyError, ValueError, TypeError) as e:
                self._json({"error": str(e)}, 400)
                return
            self._json({"saved": True})

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve(sample_dir: Path, port: int) -> None:
    if not (Path(sample_dir) / "labels.csv").exists():
        raise SystemExit(f"{sample_dir}/labels.csv does not exist; draw a sample with `study detector-sample` first")
    server = make_server(sample_dir, port)
    print(f"labeling {sample_dir}: open http://127.0.0.1:{server.server_address[1]}/  (Ctrl-C stops; labels save as you go)",
          flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
