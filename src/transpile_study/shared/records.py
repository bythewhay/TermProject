"""Run records: JSONL logs keyed by (task, kind/input/condition, config, run).

Resume after a crash depends on these, so a torn last line (torn_tail_start) is dropped by records() and cut
by the next append(), both with a warning, while corruption anywhere else is an error.
"""
from __future__ import annotations

import json
import re
import threading
import warnings
from collections.abc import Collection, Iterable, Sequence
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

CALL_KEY = ("task_id", "kind", "config", "run")
ANNOTATION_KEY = ("task_id", "input", "config", "run")   # input "S1" | "reference"; config None for reference
TRANSPILE_KEY = ANNOTATION_KEY
EVAL_KEY = ("task_id", "condition", "config", "run")     # config None for A_oracle
CONDITIONS = ("C0", "A", "B", "A_oracle", "B_oracle")
HEADER_CHECK_FILE = "header_check.jsonl"   # `study header-check` records, beside evals.jsonl, never in it   # the analysed conditions; evals also hold S1_python


def run_path(run_id: str, run: int | None) -> Path:
    """runs/<id> when run is None (pilot-01 layout), else runs/<id>/run-<n>."""
    base = Path("runs") / run_id
    return base if run is None else base / f"run-{run}"


def run_id_of(path: Path) -> str:
    """runs/main/run-2 -> "main"; runs/pilot-01 -> "pilot-01"."""
    path = Path(path)
    return path.parent.name if path.name.startswith("run-") else path.name


def run_number(path: Path) -> int:
    """runs/main/run-2 -> 2; runs/pilot-01 -> 1 (the flat layout holds run 1)."""
    name = Path(path).name
    return int(name.removeprefix("run-")) if name.startswith("run-") else 1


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
        """Cut a torn last line (torn_tail_start), so the next record starts a fresh line and records() keeps
        exactly what it showed before."""
        if not self.path.exists():
            return
        data = self.path.read_bytes()
        if (start := torn_tail_start(data)) is not None:
            if data[start:].strip():
                warnings.warn(f"{self.path}: truncating torn last line", stacklevel=3)
            with open(self.path, "r+b") as f:
                f.truncate(start)

    def records(self) -> list[dict]:
        if not self.path.exists():
            return []
        data = self.path.read_bytes()
        start = torn_tail_start(data)
        if start is None:
            start = len(data)
        elif data[start:].strip():
            warnings.warn(f"{self.path}: ignoring torn last line", stacklevel=2)
        out = []
        for i, line in enumerate(str(memoryview(data)[:start], "utf-8").split("\n")):
            if not line.strip():
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise ValueError(f"{self.path}:{i + 1}: corrupt record: {e}") from e
        return out


def torn_tail_start(data: bytes) -> int | None:
    """The byte offset where a JSONL file's torn last line starts, or None if it has none. A last line without
    its newline is torn (a crash cut the write), and so is a newline-terminated last line that does not parse;
    an unparseable line anywhere else is corruption."""
    if not data.endswith(b"\n"):
        return data.rfind(b"\n") + 1
    end = len(data)
    while end and data[end - 1] in b" \t\r\n":   # skip trailing blank lines without copying a large log
        end -= 1
    if not end:
        return None
    start = data.rfind(b"\n", 0, end) + 1
    try:
        json.loads(data[start:end].decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return start
    return None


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


def eval_keys(state: RunState, tasks: Collection[str]) -> tuple[list[tuple], list[str]]:
    """Every EVAL_KEY of these task ids whose upstream records are complete and not yet evaluated, plus
    warnings naming the ones whose generation is incomplete. `study evaluate` runs these keys; the analysis
    counts them as pending."""
    wanted: list[tuple] = []
    warns: list[str] = []

    def incomplete(key: tuple, missing: str) -> None:
        warns.append(f"{key}: generation incomplete (no {missing}); not evaluated yet")

    for (task, kind, config, run), call in sorted(state.calls.items(), key=repr):
        if task not in tasks:
            continue
        if kind == "C0":
            wanted.append((task, "C0", config, run))
        elif kind == "BO":
            wanted.append((task, "B_oracle", config, run))
        elif kind == "S1":
            wanted.append((task, "S1_python", config, run))
            if not needs_b(call):
                wanted += [(task, "A", config, run), (task, "B", config, run)]
                continue
            if (task, "S1", config, run) in state.transpiles:
                wanted.append((task, "A", config, run))
            else:
                incomplete((task, "A", config, run), "transpile")
            if (task, "B", config, run) in state.calls:
                wanted.append((task, "B", config, run))
            else:
                incomplete((task, "B", config, run), "B call")
    for (task, inp, _, run) in sorted(state.transpiles, key=repr):
        if inp == "reference" and task in tasks:
            wanted.append((task, "A_oracle", None, run))
    started = {(task, run) for task, _, _, run in [*state.calls, *state.annotations] if task in tasks}
    for task, run in sorted(started, key=repr):
        if (task, "reference", None, run) not in state.transpiles:
            incomplete((task, "A_oracle", None, run), "reference transpile")
    return [k for k in wanted if k not in state.evals], warns


# The main run compiled py2many's output with -I/opt/include, which misses cppitertools' headers; such a
# compile measured only the failed #include (report/notes.md, "Harness error: cppitertools include path").
CPPITERTOOLS_MISSING = re.compile(r"cppitertools/\S+\.hpp: No such file or directory")
# cc1plus killed by the main run's 16 MB RLIMIT_FSIZE (report/notes.md, "Harness error: file size limit"). The log
# keeps only the head of stderr, which can end just after "internal compiler error:"; no other ICE occurred.
FILE_SIZE_LIMIT = re.compile(r"g\+\+: internal compiler error:(?: File size limit exceeded signal terminated program cc1plus|\s*$)")
HARNESS_ERRORS = (CPPITERTOOLS_MISSING, FILE_SIZE_LIMIT)   # a record that failed on one gives no times


def failed_on_harness_error(rec: dict) -> bool:
    return any(p.search(rec.get("log") or "") for p in HARNESS_ERRORS)


def eval_history(path: Path, current: dict[tuple, dict]) -> tuple[dict[tuple, dict], dict[tuple, dict]]:
    """(latest evals, original evals). A redo re-evaluates everything and archives the old file as
    evals.<timestamp>.jsonl; the new evals.jsonl is partial only when the redo was interrupted. So the
    latest are the archives in order with the current file on top, and the originals are the oldest
    record per key, which keeps the first compile and test times. A record that failed on a harness error
    (the missing cppitertools headers, or cc1plus killed by the 16 MB file size limit) is never an original,
    so its key takes the redo's times."""
    latest: dict[tuple, dict] = {}
    originals: dict[tuple, dict] = {}
    archives = [by_key(JsonlLog(a).records(), EVAL_KEY) for a in sorted(path.glob("evals.*.jsonl"))]
    for evals in [*archives, current]:
        for key, rec in evals.items():
            latest[key] = rec
            if not failed_on_harness_error(rec):
                originals.setdefault(key, rec)
    return latest, originals
