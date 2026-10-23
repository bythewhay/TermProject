"""One Attempt per (task, condition, configuration, run), built from a run's JSONL records."""
from __future__ import annotations

from collections.abc import Collection, Sequence
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from transpile_study.evaluate.components.inputs import CONDITIONS
from transpile_study.shared.caps import simulate_cap
from transpile_study.shared.records import EVAL_KEY, JsonlLog, RunState, by_key, load_state
from transpile_study.shared.tasks import Task
from transpile_study.shared.units import STEPS, step_key, step_table

CHARGED = ("prefill", "decode", "annotation", "transpile", "compile")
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
    """(latest evals, original evals). A redo re-evaluates everything and archives the old file as
    evals.<timestamp>.jsonl; the new evals.jsonl is partial only when the redo was interrupted. So the
    latest are the archives in order with the current file on top, and the originals are the oldest
    record per key, which keeps the first compile and test times."""
    latest: dict[tuple, dict] = {}
    originals: dict[tuple, dict] = {}
    archives = [by_key(JsonlLog(a).records(), EVAL_KEY) for a in sorted(path.glob("evals.*.jsonl"))]
    for evals in [*archives, current]:
        for key, rec in evals.items():
            latest[key] = rec
            originals.setdefault(key, rec)
    return latest, originals


def _wall_s(state: RunState, kind: str, task_id: str, config: str | None, run: int) -> float | None:
    """The unit's first started_at to last finished_at over its run steps. An oracle unit's span covers its
    own steps only, plus the duration of the reference annotation it shares with the other oracle unit."""
    unit = (task_id, kind, config)
    own, shared = [], []
    for step in STEPS[kind]:
        rec = step_table(state, step).get(step_key(unit, step, run))
        if rec is not None:
            (shared if kind in ("BO", "AO") and step == "annotate:reference" else own).append(rec)
    records = own + shared
    if not records or any(not r.get("started_at") or not r.get("finished_at") for r in records):
        return None
    def at(r, field):
        return datetime.fromisoformat(r[field])
    total = 0.0
    if own:
        total += (max(at(r, "finished_at") for r in own) - min(at(r, "started_at") for r in own)).total_seconds()
    for r in shared:
        total += (at(r, "finished_at") - at(r, "started_at")).total_seconds()
    return total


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
    cut: str | None = None   # the kind of the first call the cap newly truncates
    for kind in call_kinds:
        call = state.calls.get((task_id, kind, config, run))
        if call is None or cut == "S1":   # B behind a newly truncated S1 is dropped
            continue
        t, prefill, decode, truncated = _charge(call, cap)
        for k, v in t.items():
            tokens[k] += v
        seconds["prefill"] += prefill
        seconds["decode"] += decode
        calls += 1
        if truncated:
            truncated_calls += 1
            if not call.get("truncated") and cut is None:
                cut = kind
    # Steps before the truncated call keep their charge; those after it are never reached.
    ref = condition in ("A_oracle", "B_oracle")
    side_key = (task_id, "reference", None, run) if ref else (task_id, "S1", config, run)
    if cut != "S1":
        if condition != "C0":
            seconds["annotation"] = (state.annotations.get(side_key) or {}).get("seconds") or 0.0
        if condition in ("A", "A_oracle"):
            seconds["transpile"] = (state.transpiles.get(side_key) or {}).get("seconds") or 0.0
    if cut:
        passed, failure_step = False, "truncation"
    else:
        passed, failure_step = ev["outcome"] == "pass", None if ev["outcome"] == "pass" else ev["outcome"]
        original = originals.get((task_id, condition, ev.get("config"), run), ev)
        for field, name in (("compile_s", "compile"), ("test_s", "test")):
            value = original.get(field)
            seconds[name] = (value if value is not None else ev.get(field)) or 0.0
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


S1_PYTHON_RAN = ("pass", "failed_test", "timeout")


def s1_python_passed(paths: Sequence[Path], tasks: dict[str, Task], exclude: Collection[str] = ()
                     ) -> dict[tuple[str, str, int], bool]:
    """(task_id, config, run) -> whether the stage-1 Python passed, only where Python actually ran
    (outcome pass, failed_test or timeout); truncated or unextracted stage 1s are left out."""
    out: dict[tuple[str, str, int], bool] = {}
    for path in map(Path, paths):
        evals, _ = _eval_history(path, load_state(path).evals)
        for (task_id, condition, config, run), ev in evals.items():
            if (condition == "S1_python" and task_id in tasks and task_id not in exclude
                    and ev["outcome"] in S1_PYTHON_RAN):
                out[(task_id, config, run)] = ev["outcome"] == "pass"
    return out
