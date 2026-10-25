"""`study classify-failures`: why attempts fail on the harness-defect tasks, and the headline metrics without them."""
from __future__ import annotations

import csv
from collections import Counter
from collections.abc import Sequence
from pathlib import Path

from transpile_study.shared.config import load_config
from transpile_study.shared.records import CONDITIONS, load_state
from transpile_study.shared.tasks import load_selected_tasks

from .components.attempts import build_attempts, eval_history
from .components.failure_causes import CAUSES, attempt_cause, compile_cause
from .report import markdown_table, summary_tables, write_csv

HEADLINE = ("tasks", "solved per run", "pass@1", "tokens per correct (total)", "seconds per correct")


def _defect_tasks(path: Path) -> dict[str, dict[str, str]]:
    """task_id -> its harness_validation row, for the tasks whose stub does not compile or whose asserts contradict."""
    with open(path, newline="", encoding="utf-8") as f:
        return {r["task_id"]: r for r in csv.DictReader(f) if r["stub_outcome"] != "pass" or r["contradictory_asserts"]}


def _defect_row(task_id: str, row: dict[str, str]) -> list[str]:
    """[task, defect, detail] for the per-task table."""
    if row["stub_outcome"] != "pass":
        return [task_id, compile_cause(row["stub_error"]), row["stub_error"].splitlines()[0] if row["stub_error"] else ""]
    return [task_id, "contradictory_asserts", f"test program lines {row['contradictory_asserts']}"]


def _cause_counts(paths: Sequence[Path], defects: dict, configs: Sequence[str]) -> list[list]:
    counts: dict[tuple[str, str, str], Counter] = {}
    for path in paths:
        evals, _ = eval_history(path, load_state(path).evals)
        for (task_id, condition, config, _run), rec in evals.items():
            if task_id not in defects or condition not in CONDITIONS:
                continue
            for c in (configs if config is None else [config]):   # oracle evals are shared by every configuration
                if c in configs:
                    counts.setdefault((task_id, condition, c), Counter())[attempt_cause(rec)] += 1
    table = [["task", "condition", "configuration", *CAUSES]]
    for (task_id, condition, config), n in sorted(counts.items()):
        table.append([task_id, condition, config, *(n[c] for c in CAUSES)])
    return table


def _headline(tables: dict) -> list[list]:
    """Combined-subset headline metrics per configuration and condition, all tasks beside without the defects."""
    def pick(table):
        head = table[0]
        cols = [head.index(name) for name in HEADLINE]
        return {(r[0], r[1]): [r[i] for i in cols] for r in table[1:] if r[head.index("subset")] == "combined"}
    both, without = pick(tables["all"]["performance"]), pick(tables["without"]["performance"])
    out = [["configuration", "condition", *(f"{m}, all tasks" for m in HEADLINE), *(f"{m}, without defects" for m in HEADLINE)]]
    for key in both:
        out.append([*key, *both[key], *without.get(key, [None] * len(HEADLINE))])
    return out


def classify_failures(config_path: str, paths: Sequence[Path], out_dir: Path) -> None:
    cfg = load_config(config_path)
    configs = list(cfg["configurations"])
    paths = [Path(p) for p in paths]
    validation = Path(cfg["dataset"]["harness_validation_file"])
    if not validation.exists():
        raise SystemExit(f"{validation} not found; run `study check-harness` first")
    defects = _defect_tasks(validation)
    tasks = {t.task_id: t for t in load_selected_tasks(cfg["dataset"]["tasks_file"])}

    per_task = [["task", "defect", "detail"], *(_defect_row(i, r) for i, r in sorted(defects.items()))]
    causes = _cause_counts(paths, defects, configs)

    everything = build_attempts(paths, tasks, configs)
    kept = build_attempts(paths, tasks, configs, exclude=set(defects))
    headline = _headline({"all": {"performance": summary_tables(everything, cfg)["performance"]},
                                     "without": {"performance": summary_tables(kept, cfg)["performance"]}})

    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    write_csv(out_dir / "untestable.csv", causes)
    n_all, n_kept = len({a.task_id for a in everything}), len({a.task_id for a in kept})
    lines = ["# Harness-defect tasks", "",
             f"{len(defects)} task(s) whose test harness does not compile against a stub, or whose asserts expect "
             f"different results for the same call, read from {validation}. "
             f"Run directories: {', '.join(map(str, paths))}.", "",
             "## Defect per task", "",
             "A compile cause for a stub that does not compile; `contradictory_asserts` for a test program no "
             "solution can pass.", "", markdown_table(per_task),
             "## Attempts by cause", "",
             "Per task, condition and configuration, counted across runs. `pass` is an attempt that passed anyway; "
             "`runtime_failure` and `early_failure` are failures other than a compile error.", "",
             markdown_table(causes),
             "## Headline metrics with and without these tasks", "",
             f"Combined subset. 'All tasks' covers {n_all} tasks, 'without defects' {n_kept}.", "",
             markdown_table(headline)]
    (out_dir / "untestable.md").write_text("\n".join(lines), encoding="utf-8")
