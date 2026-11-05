"""Hand-labeling workflow: sample traces without the detector's verdict, then score labels against it."""

from __future__ import annotations

import csv
import json
import random
from collections.abc import Sequence
from pathlib import Path
from urllib.parse import quote, unquote

from transpile_study.shared.extract import split_reasoning
from transpile_study.shared.records import JsonlLog, load_state

from .components.drafts import detect_call, prompt_python
from .stage import detectable

LABEL_COLUMNS = ["trace_id", "has_draft", "kinds", "notes"]
SEPARATOR = "=" * 30
PROMPT_MARKER = f"\n\n{SEPARATOR} PROMPT PYTHON (not part of the reasoning) {SEPARATOR}\n"


def trace_id(path: Path, call: dict) -> str:
    """Reversible: run path, task, kind, config and run, each percent-encoded and joined by "@"."""
    parts = [str(path), call["task_id"], call["kind"], str(call["config"]), str(call["run"])]
    return "@".join(quote(p, safe="") for p in parts)


def parse_trace_id(tid: str) -> tuple[Path, str, str, str, int]:
    path, task, kind, config, run = (unquote(p) for p in tid.split("@"))
    return Path(path), task, kind, config, int(run)


def _trace_text(call: dict) -> str:
    think, _ = split_reasoning(call["raw"])
    text = think
    source = prompt_python(call) if call["kind"] in ("B", "BO") else None
    if source is not None:
        text += f"{PROMPT_MARKER}{source}"
    return text


def _has_hand_labels(labels_csv: Path) -> bool:
    if not labels_csv.exists():
        return False
    with open(labels_csv, newline="", encoding="utf-8") as f:
        return any((row.get(c) or "").strip() for row in csv.DictReader(f) for c in LABEL_COLUMNS[1:])


def sample_for_labeling(
    paths: Sequence[Path], n: int, positive_share: float, seed: int, out_dir: Path
) -> None:
    """Over-samples detector positives; the detector's verdict is used to choose and never written.
    SystemExit rather than overwrite a labels.csv that holds hand labels."""
    if _has_hand_labels(Path(out_dir) / "labels.csv"):
        raise SystemExit(f"{out_dir}/labels.csv already holds hand labels; not overwriting them")
    positives: list[tuple[str, dict]] = []
    negatives: list[tuple[str, dict]] = []
    for path in map(Path, paths):
        for call in load_state(path).calls.values():
            if not detectable(call):
                continue
            hit = detect_call(call, lambda _: 0)["has_draft"]
            (positives if hit else negatives).append((trace_id(path, call), call))
    positives.sort(key=lambda x: x[0])
    negatives.sort(key=lambda x: x[0])
    rng = random.Random(seed)
    want_pos = min(len(positives), round(n * positive_share))
    want_neg = min(len(negatives), n - want_pos)
    want_pos = min(len(positives), n - want_neg)
    chosen = rng.sample(positives, want_pos) + rng.sample(negatives, want_neg)
    chosen.sort(key=lambda x: x[0])

    out_dir = Path(out_dir)
    (out_dir / "traces").mkdir(parents=True, exist_ok=True)
    (out_dir / "prompts").mkdir(exist_ok=True)
    with open(out_dir / "labels.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(LABEL_COLUMNS)
        for tid, call in chosen:
            (out_dir / "traces" / f"{tid}.txt").write_text(_trace_text(call), encoding="utf-8")
            (out_dir / "prompts" / f"{tid}.json").write_text(json.dumps(call.get("messages", []), indent=1),
                                                             encoding="utf-8")
            writer.writerow([tid, "", "", ""])


def evaluate_labels(labels_csv: Path, paths: Sequence[Path]) -> dict:
    """Trace-level precision and recall of the detections against filled `has_draft` labels: yes or no in any
    case; blank rows are skipped and anything else is an error."""
    resolved = {Path(p).resolve(): Path(p) for p in paths}
    detections: dict[Path, dict[tuple, dict]] = {}
    tp = fp = fn = n = 0
    with open(labels_csv, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            label = (row["has_draft"] or "").strip().lower()
            if not label:   # not labeled yet
                continue
            if label not in ("yes", "no"):
                raise ValueError(f"{labels_csv}:{reader.line_num}: has_draft {row['has_draft'].strip()!r} is not "
                                 f"yes or no (trace {row['trace_id']})")
            path, task, kind, config, run = parse_trace_id(row["trace_id"])
            if path.resolve() not in resolved:
                raise ValueError(f"{row['trace_id']}: run {path} is not among the given paths")
            if path.resolve() not in detections:
                recs = JsonlLog(resolved[path.resolve()] / "detections.jsonl").records()
                detections[path.resolve()] = {(r["task_id"], r["kind"], str(r["config"]), r["run"]): r for r in recs}
            rec = detections[path.resolve()].get((task, kind, config, run))
            if rec is None:
                raise ValueError(f"{row['trace_id']}: no detection; run `study detect` on {path}")
            n += 1
            predicted, actual = rec["has_draft"], label == "yes"
            tp += predicted and actual
            fp += predicted and not actual
            fn += actual and not predicted
    nan = float("nan")
    return {
        "precision": tp / (tp + fp) if tp + fp else nan,
        "recall": tp / (tp + fn) if tp + fn else nan,
        "n": n,
    }
