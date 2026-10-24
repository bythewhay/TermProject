"""Tables over a run's raw records: completeness, transpile support, annotation status, the adapter diagnostic,
A_oracle determinism."""
from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Sequence
from pathlib import Path

from transpile_study.shared.records import RunState, eval_keys, load_state, run_number
from transpile_study.shared.units import plan_units, unit_done

from .attempts import eval_history
from .tables import Table


def completeness_table(paths: Sequence[Path], states: Sequence[RunState], task_ids: Sequence[str],
                       configs: Sequence[str]) -> Table:
    """Per run directory: the generation units of these tasks that `study run` has not finished, and the
    evaluations `study evaluate` would still run (eval_keys). Both are 0 for a complete run."""
    units = plan_units(task_ids, configs)
    table = [["path", "run", "tasks", "units planned", "units not done", "evaluations pending"]]
    for path, state in zip(paths, states):
        run = run_number(path)
        pending, _ = eval_keys(state, set(task_ids))
        table.append([str(path), run, len(task_ids), len(units), sum(not unit_done(u, state, run) for u in units),
                      len(pending)])
    return table


def _inputs(states: Sequence[RunState], table: str) -> list[dict]:
    return [r for s in states for r in getattr(s, table).values()]


def _input_label(rec: dict) -> tuple[str, str]:
    return rec["input"], rec["config"] or "-"


def support_table(states: Sequence[RunState]) -> Table:
    """How often py2many produced C++ (transpile status ok), for the reference and for each stage-1 input."""
    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for rec in _inputs(states, "transpiles"):
        groups[_input_label(rec)].append(rec)
    table = [["input", "configuration", "transpiles", "ok", "support rate", "rejections by reason"]]
    for (inp, config), recs in sorted(groups.items()):
        ok = sum(r["status"] == "ok" for r in recs)
        reasons = Counter(r.get("reason") for r in recs if r["status"] != "ok")
        table.append([inp, config, len(recs), ok, ok / len(recs), "; ".join(f"{k}: {v}" for k, v in sorted(reasons.items(), key=str))])
    return table


def annotation_table(states: Sequence[RunState]) -> Table:
    """RightTyper outcomes per input (S1, reference) and configuration. "missing > 0" counts the inputs whose
    translator code still lacks a parameter or return annotation (whatever the status; -1, unparseable, is not
    counted)."""
    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for rec in _inputs(states, "annotations"):
        groups[_input_label(rec)].append(rec)
    table = [["input", "configuration", "annotations", "annotated", "unannotated", "missing > 0",
              "unannotated by reason"]]
    for (inp, config), recs in sorted(groups.items()):
        annotated = sum(r["status"] == "annotated" for r in recs)
        reasons = Counter(r.get("reason") for r in recs if r["status"] != "annotated")
        table.append([inp, config, len(recs), annotated, len(recs) - annotated,
                      sum((r.get("missing") or 0) > 0 for r in recs),
                      "; ".join(f"{k}: {v}" for k, v in sorted(reasons.items(), key=str))])
    return table


def adapter_table(paths: Sequence[Path]) -> Table:
    """Adapter diagnostic: of the C++ that failed to compile, how much compiled on its own (standalone_compiles),
    i.e. failed only once adapted to the harness."""
    counts: dict[tuple[str, str], Counter] = defaultdict(Counter)
    for path in paths:
        evals, _ = eval_history(path, load_state(path).evals)
        for (_, condition, config, _run), ev in evals.items():
            if ev["outcome"] == "compile_error":
                c = counts[(condition, config or "-")]
                c["compile errors"] += 1
                c["standalone"] += ev.get("standalone_compiles") is True
                c["not standalone"] += ev.get("standalone_compiles") is False
    table = [["condition", "configuration", "compile errors", "standalone compiles, adapted TU fails",
              "standalone also fails", "not diagnosed"]]
    for (condition, config), c in sorted(counts.items()):
        table.append([condition, config, c["compile errors"], c["standalone"], c["not standalone"],
                      c["compile errors"] - c["standalone"] - c["not standalone"]])
    return table


def determinism_table(paths: Sequence[Path]) -> Table:
    """A_oracle is deterministic given the reference: its annotated code, py2many output and outcome should not
    vary across runs. One row per field, listing the tasks that differ."""
    values: dict[str, dict[str, set]] = {f: defaultdict(set) for f in ("annotated code", "py2many output", "outcome")}
    seen: dict[str, dict[str, int]] = {f: defaultdict(int) for f in values}
    for path in paths:
        state = load_state(path)
        evals, _ = eval_history(path, state.evals)
        for field, recs, value in (
            ("annotated code", state.annotations.values(), "code"),
            ("py2many output", state.transpiles.values(), "code"),
            ("outcome", [e for k, e in evals.items() if k[1] == "A_oracle"], "outcome"),
        ):
            for rec in recs:
                if field == "outcome" or rec["input"] == "reference":
                    values[field][rec["task_id"]].add(rec.get(value))
                    seen[field][rec["task_id"]] += 1
    table = [["field", "tasks compared (two or more runs)", "tasks that differ", "differing tasks"]]
    for field, by_task in values.items():
        compared = [t for t in by_task if seen[field][t] > 1]
        differ = sorted(t for t in compared if len(by_task[t]) > 1)
        table.append([field, len(compared), len(differ), "; ".join(differ)])
    return table
