"""`study analyze`: summary.md and one CSV per table, from one or more run directories."""
from __future__ import annotations

import csv
import math
from collections.abc import Sequence
from pathlib import Path

from transpile_study.shared.config import load_config
from transpile_study.shared.records import load_state
from transpile_study.shared.tasks import load_selected_tasks, select_tasks

from .components import record_tables as rt
from .components import tables as t
from .components.attempts import Attempt, build_attempts, s1_python_passed
from .components.python_drafts import category_table, draft_tables, has_detections


def summary_tables(attempts: Sequence[Attempt], cfg: dict) -> dict[str, list[list]]:
    """The descriptive tables, from attempts alone (each a list of rows, header first)."""
    configs = list(cfg["configurations"])
    defects = t.task_issues(cfg["dataset"].get("harness_validation_file"), cfg["dataset"].get("reference_check_file"))
    return {
        "performance": t.performance_table(attempts, configs),
        "never_solved": t.never_solved_table(attempts, defects),
        "tokens_by_condition": t.tokens_by_stage_table(attempts, configs),
        "time_by_stage": t.time_by_stage_table(attempts, configs),
    }


def _cell(value: object, digits: bool = False) -> str:
    """CSV cells are raw; the markdown view rounds floats to four significant digits."""
    if value is None:
        return ""
    if isinstance(value, tuple):   # a spread's per-run values or range: raw and ";"-joined in the CSV
        shown = ["-" if v is None else _cell(v, digits) for v in value]
        return (" to " if isinstance(value, t.Range) else "; ").join(shown) if digits else ";".join(shown)
    if isinstance(value, float):
        return "nan" if math.isnan(value) else f"{value:.4g}" if digits else repr(value)
    return str(value)


def write_csv(path: Path, table: list[list]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([[_cell(v) for v in row] for row in table])


def markdown_table(table: list[list]) -> str:
    if len(table) == 1:
        return "_none_\n"
    rows = [[_cell(v, True).replace("|", "\\|").replace("\n", " ") for v in row] for row in table]
    lines = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * len(rows[0])]
    lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join(lines) + "\n"


# (table name, heading, note) in summary.md order
SECTIONS = [
    ("performance", "Performance: pass@1, tokens per correct, seconds per correct, wall time, truncation",
     "Per configuration and condition. Each metric shows its mean over runs, the per-run values and their range. "
     "Tokens and seconds per correct divide a run's whole cost, failures included, by its solved attempts. "
     "Tokens of a correct attempt is the mean over a run's solved attempts alone, failures left out. "
     "Wall seconds (mean per attempt) span the condition's own steps: A from the stage-1 call to py2many, "
     "B from the stage-1 call to the B call less py2many (Decision 18)."),
    ("tokens_by_condition", "Tokens by kind", "Totals, and the median over tasks of a task's mean over its runs."),
    ("tokens_by_stage", "Tokens by stage (per call)",
     "Each condition's tokens split into its LLM calls, as totals and per-task medians."),
    ("time_by_stage", "Time by stage", "Test seconds are measured but not charged; every other stage is charged."),
    ("never_solved", "Tasks never solved (any condition, configuration or run)",
     "For hand inspection (§4.1). Known issues come from harness_validation.csv and reference_check.csv when "
     "they exist."),
    ("stage1", "Stage-1 pass rate", "Python tests on the stage-1 output; a truncated or unextracted stage 1 counts as a failure."),
    ("support", "Support rate", "Share of py2many runs that produced C++, for the reference and for stage-1 inputs."),
    ("annotation", "Annotation status",
     ("RightTyper outcome on the reference and on stage-1 inputs; missing > 0 counts inputs that still lack an "
      "annotation.")),
    ("adapter", "Adapter diagnostic", "C++ that failed to compile: how much compiled on its own."),
    ("breakdown", "Stage-1 outcome breakdown", "Attempts by (stage-1 Python ok, C++ ok), with their tokens."),
    ("silent_repair", "Silent repair rate", "B attempts that pass although their stage-1 Python ran and failed."),
    ("rq1", "RQ1: C0 call vs S1 call",
     "Per-call tokens and time from the call records; pass rate is C0's against the stage-1 Python's. "
     "Differences are x minus y with a paired bootstrap 95% CI over tasks."),
    ("rq2", "RQ2: does annotation or translation help?", "A and B against C0; B against A; A_oracle against B_oracle."),
    ("rq3", "RQ3: thinking and few-shot against baseline and each other",
     ("Every condition with an LLM call. A_oracle makes none, so it is the same in every configuration; its one "
      "line gives its pass@1 and, as the difference, the spread of pass@1 across configurations (0 by construction).")),
    ("determinism", "A_oracle determinism across runs", "Annotated code, py2many output and outcome should not vary."),
    ("caps", "Simulated lower generation caps",
     "Calls longer than the cap are cut there and fail; cost is recharged at the call's own decode rate."),
]


def _require_unique_runs(attempts: Sequence[Attempt]) -> None:
    seen = set()
    for a in attempts:
        key = (a.task_id, a.condition, a.config, a.run)
        if key in seen:
            raise ValueError(f"run {a.run} appears in more than one --path (first duplicate: {a.task_id}, "
                             f"{a.condition}, {a.config}); give each run directory a distinct run number")
        seen.add(key)


def incomplete_block(completeness: list[list]) -> list[str]:
    """summary.md's warning lines for run directories with units not done or evaluations pending; [] if none."""
    gaps = [f"- {path}: {not_done} of {planned} generation units not done, {pending} evaluations pending"
            for path, _, _, planned, not_done, pending in completeness[1:] if not_done or pending]
    if not gaps:
        return []
    return ["**INCOMPLETE: these runs are missing records, so every table below covers only what was recorded.**",
            *gaps, "",
            ("Finish them (`study resume`, or `study run` / `study evaluate`) and analyze again; "
             "completeness.csv has the counts."), ""]


def write_analysis(config_path: str, paths: Sequence[Path], out_dir: Path, sample: str | None = None,
                   limit: int | None = None, header_fix: bool = False) -> None:
    """summary.md and the tables' CSVs. `sample` and `limit` name the tasks the runs were meant to cover (as given
    to `study run`), against which completeness is counted; by default every task in the tasks file."""
    cfg = load_config(config_path)
    configs = list(cfg["configurations"])
    paths = [Path(p) for p in paths]
    tasks = {task.task_id: task for task in load_selected_tasks(cfg["dataset"]["tasks_file"])}
    states = [load_state(p) for p in paths]
    planned = [t.task_id for t in select_tasks(cfg["dataset"]["tasks_file"], sample, limit)]
    completeness = rt.completeness_table(paths, states, planned, configs)
    calls = {key: rec for s in states for key, rec in s.calls.items()}

    attempts = build_attempts(paths, tasks, configs, header_fix=header_fix)
    _require_unique_runs(attempts)
    s1 = s1_python_passed(paths, tasks)
    tables = summary_tables(attempts, cfg)
    tables.update({
        "tokens_by_stage": t.tokens_by_call_table(attempts, calls, configs),
        "stage1": t.stage1_table(attempts, s1, configs),
        "support": rt.support_table(states),
        "annotation": rt.annotation_table(states),
        "adapter": rt.adapter_table(paths),
        "breakdown": t.breakdown_table(attempts, s1, configs),
        "silent_repair": t.silent_repair_table(attempts, s1, configs),
        "rq1": t.rq1_table(attempts, s1, calls, cfg),
        "rq2": t.rq2_table(attempts, cfg),
        "rq3": t.rq3_table(attempts, cfg),
        "determinism": rt.determinism_table(paths),
        "caps": t.cap_table({str(cap): build_attempts(paths, tasks, configs, cap=cap, header_fix=header_fix)
                             for cap in cfg["analysis"]["caps"]}, configs),
    })

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    write_csv(out_dir / "completeness.csv", completeness)
    warning = incomplete_block(completeness)
    if warning:
        print("\n".join(warning).rstrip(), flush=True)
    runs = sorted({a.run for a in attempts})
    fix_note = (["**Header-fix sensitivity check, not the scoring track:** every program that failed to compile "
                 "takes its outcome and times from `study header-check`, which compiled it again with "
                 "`#include <bits/stdc++.h>` first.", ""] if header_fix else [])
    lines = ["# Analysis summary", "", *fix_note, *warning,
             f"Run directories: {', '.join(map(str, paths))}. Runs: {', '.join(map(str, runs)) or 'none'}. "
             f"{len({a.task_id for a in attempts})} tasks, {len(attempts)} attempts. "
             f"Bootstrap: {cfg['analysis']['bootstrap']} draws, seed {cfg['analysis']['seed']}, resampling tasks with all their runs.", ""]
    for name, heading, note in SECTIONS:
        write_csv(out_dir / f"{name}.csv", tables[name])
        lines += [f"## {heading}", "", note, "", markdown_table(tables[name])]
    if has_detections(paths):
        rate, within = draft_tables(paths, attempts)
        write_csv(out_dir / "python_drafts.csv", rate)
        write_csv(out_dir / "python_drafts_within_task.csv", within)
        categories = category_table(paths)
        write_csv(out_dir / "python_draft_categories.csv", categories)
        lines += ["## Python drafts", "",
                  "Thinking-mode C0 traces (RQ1) and B and B_oracle (BO) traces (RQ2) per configuration: the share with a Python "
                  "draft, and draft tokens as a share of reasoning tokens (§6.3). Pooled over runs.", "",
                  markdown_table(rate),
                  "### Drafted vs not drafted, within task", "",
                  "Tasks with both drafted and non-drafted runs of the same kind and configuration: mean reasoning tokens "
                  "and pass rate, each averaged per task first and then over tasks.", "",
                  markdown_table(within),
                  "### Region categories and inline Python", "",
                  "A quotation only copies the prompt and is not a draft. An edited copy is mostly copied with some lines "
                  "changed, and a new draft copies nothing; both are drafts. Inline counts are exploratory and never make "
                  "a trace a draft: a fragment in the prompt is referenced, clear Python elsewhere is new, and a fragment "
                  "valid in both languages is ambiguous.", "",
                  markdown_table(categories)]
    (out_dir / "summary.md").write_text("\n".join(lines), encoding="utf-8")
