"""Tables over Attempts: performance, cost by stage, stage 1, and the paired comparisons.

A table is a list of rows, the first being the header.
"""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from collections.abc import Callable, Sequence
from dataclasses import replace
from pathlib import Path
from statistics import fmean, median

from transpile_study.shared.records import CONDITIONS

from .attempts import CHARGED, Attempt
from .bootstrap import bootstrap
from .metrics import (
    charged_seconds,
    generated_tokens,
    mean_of_solved,
    outcome_breakdown,
    pass_at_1,
    per_correct,
    silent_repair_rate,
    total_tokens,
    truncation_rate,
)

Table = list[list]
SUBSETS = ("humaneval", "mbpp", "combined")
STAGES = (*CHARGED, "test")


def select(attempts: Sequence[Attempt], config: str | None = None, condition: str | None = None,
           source: str | None = None) -> list[Attempt]:
    return [a for a in attempts if (config is None or a.config == config)
            and (condition is None or a.condition == condition) and (source is None or a.source == source)]


def baseline_config(configs: Sequence[str]) -> str:
    return "baseline" if "baseline" in configs else configs[0]


def _by_run(rows: Sequence[Attempt]) -> dict[int, list[Attempt]]:
    runs: dict[int, list[Attempt]] = defaultdict(list)
    for a in rows:
        runs[a.run].append(a)
    return dict(sorted(runs.items()))


class Range(tuple):
    """(min, max) of a spread; shown as 'min to max' in markdown."""


def spread(values: Sequence[float | None]) -> list:
    """[mean, per-run values (tuple), Range(min, max)] for one metric; runs with no value (None) are left out of the
    mean and range. The values stay raw; report.py decides how to show them."""
    present = [v for v in values if v is not None]
    if not present:
        return [None, tuple(values), Range()]
    return [fmean(present), tuple(values), Range((min(present), max(present)))]


def _cost_per_correct(rows: Sequence[Attempt], cost: Callable[[Attempt], float]) -> list[float | None]:
    return [v for v, _ in per_correct(rows, cost).values()]


def _solved_per_run(rows: Sequence[Attempt]) -> str:
    return "/".join(str(sum(a.passed for a in r)) for r in _by_run(rows).values())


def _spread_columns(name: str) -> list[str]:
    return [name, f"{name}, per run", f"{name}, range"]


def performance_table(attempts: Sequence[Attempt], configs: Sequence[str]) -> Table:
    header = ["configuration", "condition", "subset", "tasks", "solved per run",
              *_spread_columns("pass@1"), *_spread_columns("tokens per correct (total)"),
              *_spread_columns("tokens of a correct attempt (total)"),
              *_spread_columns("tokens per correct (generated)"), *_spread_columns("seconds per correct"),
              *_spread_columns("wall seconds"), *_spread_columns("truncation rate")]
    table = [header]
    for config in configs:
        for condition in CONDITIONS:
            for subset in SUBSETS:
                rows = select(attempts, config, condition, None if subset == "combined" else subset)
                if not rows:
                    continue
                runs = _by_run(rows)
                solved = [sum(a.passed for a in r) for r in runs.values()]
                walls = [fmean(a.wall_s for a in r if a.wall_s is not None) if any(a.wall_s is not None for a in r)
                         else None for r in runs.values()]
                table.append([
                    config, condition, subset, len({a.task_id for a in rows}), "/".join(map(str, solved)),
                    *spread([s / len(r) for s, r in zip(solved, runs.values())]),
                    *spread(_cost_per_correct(rows, total_tokens)),
                    *spread(list(mean_of_solved(rows, total_tokens).values())),
                    *spread(_cost_per_correct(rows, generated_tokens)),
                    *spread(_cost_per_correct(rows, charged_seconds)),
                    *spread(walls),
                    *spread([truncation_rate(r) for r in runs.values()]),
                ])
    return table


def task_issues(harness_validation: str | Path | None, reference_check: str | Path | None) -> dict[str, str] | None:
    """task_id -> its known issues ('' when none), from harness_validation.csv and reference_check.csv;
    None when neither exists. A failure the corrected solution fixes is not an issue: the runs use the correction."""
    issues: dict[str, list[str]] = defaultdict(list)
    found = False
    if harness_validation and Path(harness_validation).exists():
        found = True
        with open(harness_validation, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                issues[r["task_id"]] += [name for name, bad in (
                    ("stub does not compile", r["stub_outcome"] != "pass"),
                    ("asserts contradict each other", bool(r["contradictory_asserts"])),
                    ("HumanEval-X solution rejected", r["humaneval_x_outcome"] not in ("", "pass")
                     and r.get("humaneval_x_corrected_outcome", "") != "pass")) if bad]
    if reference_check and Path(reference_check).exists():
        found = True
        with open(reference_check, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                fails = r["reference_outcome"] != "pass" and r.get("reference_corrected_outcome", "") != "pass"
                issues[r["task_id"]] += ["reference fails its Python tests"] if fails else []
    return {task_id: ", ".join(names) for task_id, names in issues.items()} if found else None


def never_solved_table(attempts: Sequence[Attempt], defects: dict[str, str] | None) -> Table:
    """Tasks with no passing attempt in any condition, configuration or run, for hand inspection (§4.1)."""
    by_task: dict[str, list[Attempt]] = defaultdict(list)
    for a in attempts:
        by_task[a.task_id].append(a)
    table = [["task", "source", "attempts", "failure steps", "known issues"]]
    for task_id, rows in sorted(by_task.items()):
        if not any(a.passed for a in rows):
            steps = sorted({a.failure_step or "" for a in rows})
            defect = "" if defects is None else defects.get(task_id) or "no"
            table.append([task_id, rows[0].source, len(rows), ", ".join(steps), defect])
    return table


def tokens_by_stage_table(attempts: Sequence[Attempt], configs: Sequence[str]) -> Table:
    """Tokens by kind, as totals and as the median over tasks of a task's mean over its runs."""
    kinds = ("input", "reasoning", "output")
    table = [["configuration", "condition", *(f"{k} total" for k in kinds), *(f"{k} median per task" for k in kinds)]]
    for config in configs:
        for condition in CONDITIONS:
            rows = select(attempts, config, condition)
            if not rows:
                continue
            per_task: dict[str, list[Attempt]] = defaultdict(list)
            for a in rows:
                per_task[a.task_id].append(a)
            table.append([config, condition, *(sum(a.tokens[k] for a in rows) for k in kinds),
                          *(median(fmean(a.tokens[k] for a in r) for r in per_task.values()) for k in kinds)])
    return table


def tokens_by_call_table(attempts: Sequence[Attempt], calls: dict[tuple, dict], configs: Sequence[str]) -> Table:
    """Tokens by stage: each condition's tokens split into its LLM calls (A: S1; B: S1 and B; C0; B_oracle: BO),
    as totals and as the median over tasks of a task's mean over its runs."""
    kinds = ("input", "reasoning", "output")
    field = {"input": "prompt_tokens", "reasoning": "reasoning_tokens", "output": "output_tokens"}
    call_kinds = {"C0": ("C0",), "A": ("S1",), "B": ("S1", "B"), "B_oracle": ("BO",)}
    table = [["configuration", "condition", "call", "calls", *(f"{k} total" for k in kinds),
              *(f"{k} median per task" for k in kinds)]]
    for config in configs:
        for condition, names in call_kinds.items():
            keys = {(a.task_id, a.run) for a in select(attempts, config, condition)}
            for kind in names:
                rows = [c for (task_id, k, cfg_name, run), c in calls.items()
                        if k == kind and cfg_name == config and (task_id, run) in keys]
                if not rows:
                    continue
                per_task: dict[str, list[dict]] = defaultdict(list)
                for c in rows:
                    per_task[c["task_id"]].append(c)
                table.append([config, condition, kind, len(rows),
                              *(sum(c.get(field[k]) or 0 for c in rows) for k in kinds),
                              *(median(fmean(c.get(field[k]) or 0 for c in r) for r in per_task.values()) for k in kinds)])
    return table


def time_by_stage_table(attempts: Sequence[Attempt], configs: Sequence[str]) -> Table:
    """Seconds by stage. Test seconds are measured but not charged; every other stage is."""
    table = [["configuration", "condition", *(f"{s} total s" for s in STAGES), *(f"{s} mean s per attempt" for s in STAGES)]]
    for config in configs:
        for condition in CONDITIONS:
            rows = select(attempts, config, condition)
            if rows:
                totals = [sum(a.seconds[s] for a in rows) for s in STAGES]
                table.append([config, condition, *totals, *(t / len(rows) for t in totals)])
    return table


def stage1_table(attempts: Sequence[Attempt], s1_passed: dict[tuple[str, str, int], bool], configs: Sequence[str]) -> Table:
    """Stage-1 Python pass rate per configuration. A stage 1 that was truncated or produced no Python counts as a failure."""
    table = [["configuration", "stage-1 attempts", "Python ran", "Python passed", *_spread_columns("pass rate")]]
    for config in configs:
        rows = select(attempts, config, "A")
        if not rows:
            continue
        key = lambda a: (a.task_id, a.config, a.run)
        runs = _by_run(rows)
        table.append([config, len(rows), sum(key(a) in s1_passed for a in rows), sum(s1_passed.get(key(a), False) for a in rows),
                      *spread([sum(s1_passed.get(key(a), False) for a in r) / len(r) for r in runs.values()])])
    return table


def breakdown_table(attempts: Sequence[Attempt], s1_passed: dict[tuple[str, str, int], bool], configs: Sequence[str]) -> Table:
    table = [["configuration", "condition", "stage-1 Python ok", "C++ ok", "attempts", "tokens"]]
    for config in configs:
        for condition in ("A", "B"):
            rows = select(attempts, config, condition)
            for (py_ok, cpp_ok), (count, tokens) in sorted(outcome_breakdown(rows, s1_passed).items(), reverse=True):
                table.append([config, condition, py_ok, cpp_ok, count, tokens])
    return table


def silent_repair_table(attempts: Sequence[Attempt], s1_passed: dict[tuple[str, str, int], bool], configs: Sequence[str]) -> Table:
    table = [["configuration", "B attempts after a failed stage-1 Python", "silent repair rate"]]
    for config in configs:
        rate, n = silent_repair_rate(select(attempts, config, "B"), s1_passed)
        table.append([config, n, rate])
    return table


def cap_table(by_cap: dict[str, Sequence[Attempt]], configs: Sequence[str]) -> Table:
    """Pass@1 and cost at each simulated lower generation cap (combined over both benchmarks)."""
    table = [["cap", "configuration", "condition", "pass@1", "solved per run", "tokens per correct (total)", "tokens per correct (generated)",
              "seconds per correct", "truncation rate"]]
    for cap, attempts in by_cap.items():
        for config in configs:
            for condition in CONDITIONS:
                rows = select(attempts, config, condition)
                if rows:
                    table.append([cap, config, condition, pass_at_1(rows), _solved_per_run(rows),
                                  spread(_cost_per_correct(rows, total_tokens))[0],
                                  spread(_cost_per_correct(rows, generated_tokens))[0],
                                  spread(_cost_per_correct(rows, charged_seconds))[0], truncation_rate(rows)])
    return table


# ---- paired comparisons ----------------------------------------------------------------------

def mean_per_correct(cost: Callable[[Attempt], float]) -> Callable[[Sequence[Attempt]], float]:
    """Statistic: cost per solved attempt, averaged over runs; NaN when no run solved anything."""
    def statistic(rows: Sequence[Attempt]) -> float:
        values = [v for v in _cost_per_correct(rows, cost) if v is not None]
        return fmean(values) if values else math.nan
    return statistic


def mean_cost(cost: Callable[[Attempt], float]) -> Callable[[Sequence[Attempt]], float]:
    return lambda rows: fmean(cost(a) for a in rows)


METRICS: dict[str, Callable[[Sequence[Attempt]], float]] = {
    "pass@1": pass_at_1,
    "tokens per correct": mean_per_correct(total_tokens),
    "generated tokens per correct": mean_per_correct(generated_tokens),
    "seconds per correct": mean_per_correct(charged_seconds),
}
COMPARISON_HEADER = ["comparison", "subset", "metric", "x", "y", "x value", "y value", "difference (x - y)", "CI low",
                     "CI high", "tasks", "x solved per run", "y solved per run", "draws skipped"]


def comparison_rows(label: str, x: Sequence[Attempt], y: Sequence[Attempt], x_name: str, y_name: str, cfg: dict,
                    metrics: dict[str, Callable[[Sequence[Attempt]], float]] = METRICS) -> Table:
    """One row per subset (HumanEval, MBPP, combined) and metric. Solved counts are per run, over the common tasks."""
    out = []
    for subset in SUBSETS:
        xs = [a for a in x if subset == "combined" or a.source == subset]
        ys = [a for a in y if subset == "combined" or a.source == subset]
        common = {a.task_id for a in xs} & {a.task_id for a in ys}
        solved = [_solved_per_run([a for a in side if a.task_id in common]) for side in (xs, ys)]
        for metric, statistic in metrics.items():
            b = bootstrap(xs, ys, statistic, cfg["analysis"]["bootstrap"], cfg["analysis"]["seed"])
            out.append([label, subset, metric, x_name, y_name, b.x_value, b.y_value, b.diff, b.lo, b.hi, b.n_tasks,
                        *solved, b.skipped])
    return out


def rq2_table(attempts: Sequence[Attempt], cfg: dict) -> Table:
    """Does annotation or the translation call help? A and B against C0, B against A, and A_oracle against B_oracle."""
    table = [COMPARISON_HEADER]
    for config in cfg["configurations"]:
        for x, y in (("A", "C0"), ("B", "C0"), ("B", "A"), ("A_oracle", "B_oracle")):
            table += comparison_rows(f"{config}: {x} vs {y}", select(attempts, config, x), select(attempts, config, y),
                                     f"{config}/{x}", f"{config}/{y}", cfg)
    return table


def rq3_table(attempts: Sequence[Attempt], cfg: dict) -> Table:
    """Do thinking and few-shot help? Each configuration against baseline, and the other configurations against
    each other (a later one against an earlier one), in every condition with an LLM call. A_oracle has none, so its comparisons would be identical by construction; one sanity line instead shows
    its pass@1 and the spread of pass@1 across configurations, which must be 0."""
    configs = list(cfg["configurations"])
    base = baseline_config(configs)
    others = [c for c in configs if c != base]
    pairs = [(c, base) for c in others] + [(x, y) for i, y in enumerate(others) for x in others[i + 1:]]
    table = [COMPARISON_HEADER]
    for condition in CONDITIONS:
        if condition == "A_oracle":
            continue
        for x, y in pairs:
            table += comparison_rows(f"{condition}: {x} vs {y}", select(attempts, x, condition),
                                     select(attempts, y, condition), f"{x}/{condition}", f"{y}/{condition}", cfg)
    oracle = {config: rows for config in configs if (rows := select(attempts, config, "A_oracle"))}
    if oracle:
        rates = [pass_at_1(rows) for rows in oracle.values()]
        rows = oracle.get(base) or next(iter(oracle.values()))
        table.append(["A_oracle: configuration-independent", "combined", "pass@1", ", ".join(oracle), None,
                      pass_at_1(rows), None, max(rates) - min(rates), None, None, len({a.task_id for a in rows}),
                      _solved_per_run(rows), None, None])
    return table


def call_attempts(attempts: Sequence[Attempt], s1_passed: dict[tuple[str, str, int], bool], calls: dict[tuple, dict],
                  config: str) -> tuple[list[Attempt], list[Attempt]]:
    """(C0 call, S1 call) as attempts that carry only the call's own cost; the S1 call passes when its Python does."""
    uncharged = dict.fromkeys(STAGES, 0.0)
    c0 = [replace(a, seconds={**uncharged, "prefill": a.seconds["prefill"], "decode": a.seconds["decode"]})
          for a in select(attempts, config, "C0")]
    s1 = []
    for a in select(attempts, config, "A"):
        call = calls.get((a.task_id, "S1", config, a.run))
        if call is None:
            continue
        tokens = {"input": call.get("prompt_tokens") or 0, "reasoning": call.get("reasoning_tokens") or 0,
                  "output": call.get("output_tokens") or 0}
        seconds = {**uncharged, "prefill": (call.get("prompt_ms") or 0) / 1000, "decode": (call.get("predicted_ms") or 0) / 1000}
        passed = s1_passed.get((a.task_id, config, a.run), False)
        s1.append(replace(a, condition="S1", passed=passed, failure_step=None if passed else "stage1", tokens=tokens,
                          seconds=seconds, calls=1, truncated_calls=int(bool(call.get("truncated")))))
    return c0, s1


def rq1_table(attempts: Sequence[Attempt], s1_passed: dict[tuple[str, str, int], bool], calls: dict[tuple, dict],
              cfg: dict) -> Table:
    """The C0 call against the S1 call: pass rate (C0 against the stage-1 Python), tokens and time."""
    metrics = {**METRICS, "tokens per call": mean_cost(total_tokens),
               "generated tokens per call": mean_cost(generated_tokens), "seconds per call": mean_cost(charged_seconds)}
    table = [COMPARISON_HEADER]
    for config in cfg["configurations"]:
        c0, s1 = call_attempts(attempts, s1_passed, calls, config)
        table += comparison_rows(f"{config}: C0 call vs S1 call", c0, s1, f"{config}/C0", f"{config}/S1", cfg, metrics)
    return table
