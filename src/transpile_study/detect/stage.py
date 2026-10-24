"""`study detect`: Python-draft detections for a run's thinking C0, B and BO calls."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from transpile_study.shared.config import load_config
from transpile_study.shared.control import StopFlag
from transpile_study.shared.inference.client import LlamaClient
from transpile_study.shared.inference.server import LlamaServer
from transpile_study.shared.records import CALL_KEY, JsonlLog, load_state, now_iso

from .components.drafts import detect_call

DETECTED_KINDS = ("C0", "B", "BO")


def detectable(call: dict) -> bool:
    return bool(call.get("thinking")) and call.get("kind") in DETECTED_KINDS and bool(call.get("raw"))


def _pending(path: Path) -> list[dict]:
    done = {
        tuple(r.get(f) for f in CALL_KEY)
        for r in JsonlLog(path / "detections.jsonl").records()
    }
    return [c for key, c in load_state(path).calls.items() if detectable(c) and key not in done]


def _run(path: Path, pending: list[dict], count_tokens: Callable[[str], int], stop: StopFlag | None) -> None:
    log = JsonlLog(path / "detections.jsonl")
    for call in pending:
        if stop is not None and stop.is_set():
            return
        record = {f: call.get(f) for f in CALL_KEY}
        record.update(detect_call(call, count_tokens))
        record["detected_at"] = now_iso()
        log.append(record)


def detect_run(
    config_path: str,
    path: Path,
    stop: StopFlag | None = None,
    count_tokens: Callable[[str], int] | None = None,
) -> None:
    """Resumable. Without `count_tokens`, tokenizes with a CPU-only llama server on port + 1."""
    path = Path(path)
    pending = _pending(path)
    if not pending:
        return
    if count_tokens is not None:
        _run(path, pending, count_tokens, stop)
        return
    cfg = load_config(config_path)
    model = load_config(f"configs/models/{cfg['model']}.yaml")
    server_cfg = {**cfg["server"], "n_gpu_layers": 0, "port": cfg["server"]["port"] + 1}
    with LlamaServer(
        str(Path(cfg["llama_bin"]).expanduser()),
        str(Path(model["path"]).expanduser()),
        server_cfg,
        path / "detect-server.log",
    ) as server:
        client = LlamaClient(server.base_url)
        try:
            _run(path, pending, client.count_tokens, stop)
        finally:
            client.close()
