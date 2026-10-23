"""Run records: JSONL logs keyed by (task, kind/input/condition, config, run).

Resume after a crash depends on these, so a half-written last line is dropped
(with a warning) while corruption anywhere else is an error.
"""
from __future__ import annotations

import json
import threading
import warnings
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

CALL_KEY = ("task_id", "kind", "config", "run")
ANNOTATION_KEY = ("task_id", "input", "config", "run")   # input "S1" | "reference"; config None for reference
TRANSPILE_KEY = ANNOTATION_KEY
EVAL_KEY = ("task_id", "condition", "config", "run")     # config None for A_oracle


def run_path(run_id: str, run: int | None) -> Path:
    """runs/<id> when run is None (pilot-01 layout), else runs/<id>/run-<n>."""
    base = Path("runs") / run_id
    return base if run is None else base / f"run-{run}"


def run_id_of(path: Path) -> str:
    """runs/main/run-2 -> "main"; runs/pilot-01 -> "pilot-01"."""
    path = Path(path)
    return path.parent.name if path.name.startswith("run-") else path.name


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


class JsonlLog:
    def __init__(self, path: Path):
        self.path = Path(path)
        self._lock = threading.Lock()
        self._tail_checked = False

    def append(self, record: dict) -> None:
        line = json.dumps(record, ensure_ascii=False) + "\n"
        with self._lock:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            if not self._tail_checked:
                self._drop_torn_tail()
                self._tail_checked = True
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(line)
                f.flush()

    def _drop_torn_tail(self) -> None:
        """A crash can leave a last line without its newline; cut it so the next record starts a fresh line."""
        if not self.path.exists():
            return
        data = self.path.read_bytes()
        if data and not data.endswith(b"\n"):
            with open(self.path, "r+b") as f:
                f.truncate(data.rfind(b"\n") + 1)

    def records(self) -> list[dict]:
        if not self.path.exists():
            return []
        lines = self.path.read_text(encoding="utf-8").splitlines()
        while lines and not lines[-1].strip():
            lines.pop()
        out = []
        for i, line in enumerate(lines):
            if not line.strip():
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as e:
                if i == len(lines) - 1:
                    warnings.warn(f"{self.path}: ignoring torn last line", stacklevel=2)
                else:
                    raise ValueError(f"{self.path}:{i + 1}: corrupt record: {e}") from e
        return out


def by_key(records: Iterable[dict], fields: Sequence[str]) -> dict[tuple, dict]:
    return {tuple(r.get(f) for f in fields): r for r in records}


def needs_b(call: dict) -> bool:
    return call.get("kind") == "S1" and not call.get("truncated") and call.get("extraction") == "ok"


@dataclass(frozen=True)
class RunState:
    calls: dict[tuple, dict]
    annotations: dict[tuple, dict]
    transpiles: dict[tuple, dict]
    evals: dict[tuple, dict]


def load_state(path: Path) -> RunState:
    path = Path(path)
    def load(name: str, key: Sequence[str]) -> dict[tuple, dict]:
        return by_key(JsonlLog(path / f"{name}.jsonl").records(), key)
    return RunState(
        calls=load("calls", CALL_KEY),
        annotations=load("annotations", ANNOTATION_KEY),
        transpiles=load("transpiles", TRANSPILE_KEY),
        evals=load("evals", EVAL_KEY),
    )
