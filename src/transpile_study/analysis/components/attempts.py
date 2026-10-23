"""One Attempt per (task, condition, configuration, run), built from a run's JSONL records."""
from __future__ import annotations

from collections.abc import Collection, Sequence
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from transpile_study.shared.caps import simulate_cap
from transpile_study.shared.records import EVAL_KEY, JsonlLog, RunState, by_key, load_state
from transpile_study.shared.tasks import Task
from transpile_study.shared.units import STEPS, step_key, step_table

CHARGED = ("prefill", "decode", "annotation", "transpile", "compile")
CONDITIONS = ("C0", "A", "B", "A_oracle", "B_oracle")
# condition -> the generation unit kind that produces it
UNIT_KIND = {"C0": "C0", "A": "S1", "B": "S1", "A_oracle": "AO", "B_oracle": "BO"}


@dataclass(frozen=True)
class Attempt:
    """One condition on one task in one configuration and run."""
    task_id: str
    source: str
    condition: str
    config: str
    run: int
    passed: bool
    failure_step: str | None
    tokens: dict[str, int]      # input, reasoning, output
    seconds: dict[str, float]   # prefill, decode, annotation, transpile, compile, test
    wall_s: float | None        # the generation unit's first started_at to last finished_at
    calls: int
    truncated_calls: int


def _eval_history(path: Path, current: dict[tuple, dict]) -> tuple[dict[tuple, dict], dict[tuple, dict]]:
    """(latest evals, original evals). A redo leaves evals.jsonl with only the redone records, so the
    latest are the archived evals.<timestamp>.jsonl in order with the current file on top; the originals
    are the oldest record per key, which keeps the first compile and test times."""
    latest: dict[tuple, dict] = {}
    originals: dict[tuple, dict] = {}
    archives = [by_key(JsonlLog(a).records(), EVAL_KEY) for a in sorted(path.glob("evals.*.jsonl"))]
    for evals in [*archives, current]:
        for key, rec in evals.items():
            latest[key] = rec
            originals.setdefault(key, rec)
    return latest, originals


def _wall_s(state: RunState, kind: str, task_id: str, config: str | None, run: int) -> float | None:
    unit = (task_id, kind, config)
    records = []
    for step in STEPS[kind]:
        rec = step_table(state, step).get(step_key(unit, step, run))
        if rec is not None:
            records.append(rec)
    if not records or any(not r.get("started_at") or not r.get("finished_at") for r in records):
        return None
    start = min(datetime.fromisoformat(r["started_at"]) for r in records)
    end = max(datetime.fromisoformat(r["finished_at"]) for r in records)
    return (end - start).total_seconds()


def _charge(call: dict, cap: int | None) -> tuple[dict[str, int], float, float, bool]:
    """(tokens, prefill s, decode s, truncated) of one call, under `cap` when given."""
    reasoning, output = call.get("reasoning_tokens") or 0, call.get("output_tokens") or 0
    prefill = (call.get("prompt_ms") or 0) / 1000
    decode = (call.get("predicted_ms") or 0) / 1000
    truncated = bool(call.get("truncated"))
    if cap is not None:
        total, capped = simulate_cap(call, cap)
        if capped:
            reasoning = min(reasoning, cap)
            output = cap - reasoning
            decode = total - prefill
            truncated = True
    return {"input": call.get("prompt_tokens") or 0, "reasoning": reasoning, "output": output}, prefill, decode, truncated


def _build(state: RunState, evals: dict[tuple, dict], originals: dict[tuple, dict], tasks: dict[str, Task], configs: Sequence[str],
           cap: int | None, exclude: Collection[str]) -> list[Attempt]:
    attempts: list[Attempt] = []
    for (task_id, condition, eval_config, run), ev in evals.items():
        if condition not in CONDITIONS or task_id not in tasks or task_id in exclude:
            continue
        targets = list(configs) if eval_config is None else [eval_config]
        for config in targets:
            if config not in configs:
                continue
            attempts.append(_attempt(state, originals, tasks[task_id], condition, config, run, ev, cap))
    return attempts


def _attempt(state: RunState, originals: dict[tuple, dict], task: Task, condition: str, config: str, run: int,
             ev: dict, cap: int | None) -> Attempt:
    task_id = ev["task_id"]
    call_kinds = {"C0": ("C0",), "A": ("S1",), "B": ("S1", "B"), "A_oracle": (), "B_oracle": ("BO",)}[condition]
    tokens = {"input": 0, "reasoning": 0, "output": 0}
    seconds = {"prefill": 0.0, "decode": 0.0, "annotation": 0.0, "transpile": 0.0, "compile": 0.0, "test": 0.0}
    calls = truncated_calls = 0
    cut_at_truncation = False
    for kind in call_kinds:
        call = state.calls.get((task_id, kind, config, run))
        if call is None:
            continue
        if cut_at_truncation:   # B whose S1 is now truncated is dropped
            continue
        t, prefill, decode, truncated = _charge(call, cap)
        for k, v in t.items():
            tokens[k] += v
        seconds["prefill"] += prefill
        seconds["decode"] += decode
        calls += 1
        if truncated:
            truncated_calls += 1
            if cap is not None and not call.get("truncated"):
                cut_at_truncation = True
    # downstream steps are not reached once a call is newly truncated; an A attempt's S1 can be cut too
    if cut_at_truncation:
        passed, failure_step = False, "truncation"
    else:
        passed, failure_step = ev["outcome"] == "pass", None if ev["outcome"] == "pass" else ev["outcome"]
        original = originals.get((task_id, condition, ev.get("config"), run), ev)
        seconds["compile"] = original.get("compile_s") or 0.0
        seconds["test"] = original.get("test_s") or 0.0
        ref = condition in ("A_oracle", "B_oracle")
        ann_key = (task_id, "reference", None, run) if ref else (task_id, "S1", config, run)
        if condition != "C0":
            seconds["annotation"] = (state.annotations.get(ann_key) or {}).get("seconds") or 0.0
        if condition in ("A", "A_oracle"):
            seconds["transpile"] = (state.transpiles.get(ann_key) or {}).get("seconds") or 0.0
    kind = UNIT_KIND[condition]
    wall = _wall_s(state, kind, task_id, None if kind == "AO" else config, run)
    return Attempt(task_id, task.source, condition, config, run, passed, failure_step, tokens, seconds, wall,
                   calls, truncated_calls)


def build_attempts(paths: Sequence[Path], tasks: dict[str, Task], configs: Sequence[str],
                   cap: int | None = None, exclude: Collection[str] = ()) -> list[Attempt]:
    """Attempts from the run directories in `paths`, under a lower generation `cap` when given."""
    out: list[Attempt] = []
    for path in map(Path, paths):
        state = load_state(path)
        evals, originals = _eval_history(path, state.evals)
        out += _build(state, evals, originals, tasks, configs, cap, exclude)
    return out
