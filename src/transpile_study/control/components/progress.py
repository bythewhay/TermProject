"""`study status`: how far each run's generation and evaluation got, read from its records."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, timezone

from transpile_study.control.components.process import is_start_process
from transpile_study.control.components.state import LIVE
from transpile_study.shared.records import (
    ANNOTATION_KEY, CALL_KEY, EVAL_KEY, TRANSPILE_KEY, JsonlLog, RunState, by_key, run_path,
)
from transpile_study.shared.units import STEPS, Unit, plan_units, step_key, step_table, unit_done

TABLES = {"calls": CALL_KEY, "annotations": ANNOTATION_KEY, "transpiles": TRANSPILE_KEY, "evals": EVAL_KEY}
EVALS_PER_TASK_CONFIG = 5   # C0, S1_python, A, B, B_oracle per (task, config); A_oracle once per task
RATE_WINDOW = 50            # rates over the last 50 completed units (or evaluations)


@dataclass(frozen=True)
class RunProgress:
    run: int
    units_done: int
    units_total: int               # n_tasks × configs × 3 + n_tasks
    evals_done: int
    evals_total: int               # n_tasks × configs × 5 + n_tasks
    duplicates: int                # records whose key an earlier record of the same file already has
    last_activity: datetime | None
    units_per_hour: float | None   # over the last 50 completed units
    evals_per_hour: float | None   # over the last 50 evaluations


def progress(run_id: str, cfg: dict, runs: Sequence[int], task_ids: Sequence[str]) -> list[RunProgress]:
    configs = list(cfg["configurations"])
    units = plan_units(task_ids, configs)
    wanted = set(task_ids)
    evals_total = len(task_ids) * len(configs) * EVALS_PER_TASK_CONFIG + len(task_ids)
    out = []
    for n in runs:
        path = run_path(run_id, n)
        records = {name: JsonlLog(path / f"{name}.jsonl").records() for name in TABLES}
        tables = {name: by_key(records[name], key) for name, key in TABLES.items()}
        state = RunState(**tables)
        done = [u for u in units if unit_done(u, state, n)]
        evals = [rec for key, rec in state.evals.items() if key[0] in wanted]
        finished = [t for recs in records.values() for t in map(_finished_at, recs) if t]
        out.append(RunProgress(
            run=n,
            units_done=len(done),
            units_total=len(units),
            evals_done=len(evals),
            evals_total=evals_total,
            duplicates=sum(len(records[name]) - len(tables[name]) for name in TABLES),
            last_activity=max(finished, default=None),
            units_per_hour=_per_hour([_unit_finished(u, state, n) for u in done]),
            evals_per_hour=_per_hour([_finished_at(rec) for rec in evals]),
        ))
    return out


def _finished_at(record: dict) -> datetime | None:
    return datetime.fromisoformat(record["finished_at"]) if record.get("finished_at") else None


def _unit_finished(unit: Unit, state: RunState, run: int) -> datetime | None:
    """When a completed unit's last recorded step finished."""
    times = [_finished_at(rec) for step in STEPS[unit[1]]
             if (rec := step_table(state, step).get(step_key(unit, step, run)))]
    return max((t for t in times if t), default=None)


def _per_hour(times: Sequence[datetime | None]) -> float | None:
    """Completions per hour over the last RATE_WINDOW completion times; None with fewer than two."""
    last = sorted(t for t in times if t)[-RATE_WINDOW:]
    span = (last[-1] - last[0]).total_seconds() if len(last) >= 2 else 0
    return (len(last) - 1) * 3600 / span if span > 0 else None


# ---- rendering ------------------------------------------------------------------------------

def process_state(run_id: str, state: dict | None) -> str:
    """The recorded status, except that a live status whose process is gone shows as "died": also when its
    pid is alive but is no longer `study start` for this run (the kernel reused it)."""
    if state is None:
        return "not started"
    pid = state.get("pid")
    if state["status"] in LIVE and not (pid and is_start_process(pid, run_id)):
        return "died"
    return state["status"]


def render_status(run_id: str, state: dict | None, runs: list[RunProgress], now: datetime) -> str:
    shown = process_state(run_id, state)
    if state is None:
        lines = ["status: not started with `study start`"]
    else:
        pid = state.get("pid")
        if shown == "died":
            head = f"died (pid {pid} exited without recording an outcome)" if pid else "died (no process was recorded)"
        elif shown == "failed":
            head = f"failed: {state.get('error')}"
        else:
            head = shown + (f" (pid {pid})" if pid and shown in LIVE else "")
        lines = [f"status: {head}", f"step: {state.get('step') or '-'}"]
        if state.get("started_at"):
            lines.append(f"started {_when(state['started_at'])}, updated {_when(state['updated_at'])}")
    for p in runs:
        last = f"{_when(p.last_activity)} ({_duration((now - p.last_activity).total_seconds())} ago)" \
            if p.last_activity else "-"
        lines.append(f"run-{p.run}: units {p.units_done}/{p.units_total}, evals {p.evals_done}/{p.evals_total}, "
                     f"duplicates: {p.duplicates}, last activity {last}")
    if shown == "running" and (eta := _eta(state["step"], runs)):
        lines.append(eta)
    return "\n".join(lines)


def status_line(run_id: str, state: dict) -> str:
    """One line of `study status` without --run-id."""
    return f"{run_id}: {process_state(run_id, state)}, step {state.get('step') or '-'}, updated {_when(state['updated_at'])}"


def _eta(step: str | None, runs: list[RunProgress]) -> str | None:
    """The time left in the current run-<n> or evaluate-<n> step, at the run's recent rate."""
    stage, _, n = (step or "").partition("-")
    p = next((p for p in runs if stage in ("run", "evaluate") and str(p.run) == n), None)
    if p is None:
        return None
    what, left, rate = ("units", p.units_total - p.units_done, p.units_per_hour) if stage == "run" else \
        ("evals", p.evals_total - p.evals_done, p.evals_per_hour)
    if rate is None:
        return f"ETA {step}: not known yet"
    return f"ETA {step}: {_duration(left / rate * 3600)} ({left} {what} left at {rate:.1f} {what}/h)"


def _when(t: datetime | str) -> str:
    t = datetime.fromisoformat(t) if isinstance(t, str) else t
    return t.astimezone(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def _duration(seconds: float) -> str:
    minutes = round(seconds / 60)
    return f"{minutes} min" if minutes < 60 else f"{minutes // 60} h {minutes % 60:02d} min"
