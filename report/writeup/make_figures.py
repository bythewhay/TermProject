"""Figures and the failure-step table for the report, from results/main and the main run's records.

Run from the repository root:  .venv/bin/python report/writeup/make_figures.py
Writes report/writeup/figs/{cost_accuracy,failure_steps}.pdf and report/writeup/data/failure_steps.csv.
"""
from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
RUNS = [ROOT / f"runs/main/run-{i}" for i in (1, 2, 3)]
CONFIGS = ["baseline", "few-shot", "thinking"]
CONDITIONS = ["C0", "A", "B", "A_oracle", "B_oracle"]
LABEL = {"C0": "C0", "A": "A", "B": "B", "A_oracle": "A-oracle", "B_oracle": "B-oracle"}

# Reference categorical palette (dataviz skill), fixed order, validated for light mode.
SERIES = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#6250d6"]
INK, INK2, MUTED, GRID, AXIS, SURFACE = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#ffffff"
HEADER = re.compile(r"is defined in header")

plt.rcParams.update({
    "font.family": "serif", "font.size": 8, "axes.edgecolor": AXIS, "axes.labelcolor": INK2,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6, "legend.frameon": False,
    "savefig.facecolor": SURFACE, "axes.facecolor": SURFACE,
})


def performance() -> dict[tuple[str, str], dict]:
    rows = csv.DictReader(open(ROOT / "results/main/performance.csv"))
    return {(r["configuration"], r["condition"]): r for r in rows if r["subset"] == "combined"}


def cost_accuracy(perf: dict) -> None:
    """pass@1 against tokens per correct (log), one colour per condition, one marker per configuration."""
    fig, ax = plt.subplots(figsize=(3.45, 2.5))
    markers = {"baseline": "o", "few-shot": "s", "thinking": "^"}
    for i, cond in enumerate(["C0", "A", "B", "B_oracle"]):
        colour = SERIES[i]
        pts = [(float(perf[c, cond]["tokens per correct (total)"]), float(perf[c, cond]["pass@1"])) for c in CONFIGS]
        ax.plot(*zip(*pts), color=colour, lw=1, alpha=0.5, zorder=1)
        for c, (x, y) in zip(CONFIGS, pts):
            ax.scatter(x, y, s=30, marker=markers[c], color=colour, edgecolor=SURFACE, linewidth=1.2, zorder=3)
        # direct label next to the thinking point (rightmost)
        x, y = pts[-1]
        ax.annotate(LABEL[cond], (x, y), xytext=(6, -3), textcoords="offset points", color=INK, fontsize=8)
    ax.set_xscale("log")
    ax.set_xlim(300, 40000)
    ax.set_ylim(0, 0.9)
    ax.set_xlabel("tokens per correct solution (log scale)")
    ax.set_ylabel("pass@1")
    ax.grid(True, which="major", color=GRID, lw=0.5)
    ax.set_axisbelow(True)
    handles = [plt.Line2D([], [], marker=m, ls="", color=INK2, markersize=5, label=c) for c, m in markers.items()]
    ax.legend(handles=handles, loc="upper left", fontsize=7, handletextpad=0.2, borderaxespad=0.2)
    ax.text(330, 0.215, "A-oracle: 0 tokens, pass@1 0.195", color=INK2, fontsize=6.5, va="bottom")
    ax.axhline(0.195, color=MUTED, lw=0.6, ls=(0, (3, 2)), zorder=0)
    fig.tight_layout(pad=0.3)
    fig.savefig(OUT / "figs/cost_accuracy.pdf")
    plt.close(fig)


def failure_steps() -> list[dict]:
    """Share of attempts at each first failing step, with compile errors that name a missing standard
    header split out. Uses the same attempts as `study analyze`."""
    from transpile_study.analysis.components.attempts import build_attempts
    from transpile_study.shared.config import load_config
    from transpile_study.shared.tasks import load_selected_tasks

    cfg = load_config(str(ROOT / "configs/experiment.yaml"))
    tasks = {t.task_id: t for t in load_selected_tasks(str(ROOT / cfg["dataset"]["tasks_file"]))}
    attempts = build_attempts(RUNS, tasks, CONFIGS)
    logs: dict[tuple, str] = {}
    for path in RUNS:
        for line in open(path / "evals.jsonl"):
            d = json.loads(line)
            logs[d["task_id"], d["condition"], d["config"], int(d["run"])] = d.get("log") or ""
    counts: dict[tuple[str, str], Counter] = defaultdict(Counter)
    for a in attempts:
        step = a.failure_step or "pass"
        if step == "compile_error":
            log = logs.get((a.task_id, a.condition, a.config, a.run)) or logs.get((a.task_id, a.condition, None, a.run), "")
            if HEADER.search(log):
                step = "missing_header"
        if step in ("sanitizer_error", "timeout", "truncation", "extraction"):
            step = "other"
        counts[a.config, a.condition][step] += 1
    rows = []
    for cond in CONDITIONS:
        for config in CONFIGS:
            if cond == "A_oracle" and config != "baseline":
                continue
            c = counts[config, cond]
            n = sum(c.values())
            rows.append({"configuration": "-" if cond == "A_oracle" else config, "condition": cond, "attempts": n,
                         **{s: c[s] / n for s in STEPS}})
    with open(OUT / "data/failure_steps.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return rows


STEPS = ["pass", "missing_header", "compile_error", "transpiler_rejection", "failed_test", "other"]
STEP_LABEL = {"pass": "pass", "missing_header": "compile: missing header", "compile_error": "compile: other",
              "transpiler_rejection": "py2many rejection", "failed_test": "failed test",
              "other": "sanitizer, timeout, truncation"}


def failure_figure(rows: list[dict]) -> None:
    fig, ax = plt.subplots(figsize=(7.0, 3.2))
    labels = [f"{LABEL[r['condition']]}" + ("" if r["condition"] == "A_oracle" else f", {r['configuration']}")
              for r in rows]
    # one slot per row, plus a half-row gap between conditions; top to bottom
    y, pos, prev = [], 0.0, None
    for r in rows:
        if prev is not None and r["condition"] != prev:
            pos += 0.5
        y.append(-pos)
        pos += 1
        prev = r["condition"]
    left = [0.0] * len(rows)
    for i, step in enumerate(STEPS):
        widths = [r[step] for r in rows]
        ax.barh(y, widths, left=left, height=0.72, color=SERIES[i], edgecolor=SURFACE, linewidth=1.0,
                label=STEP_LABEL[step])
        for yy, l, w in zip(y, left, widths):
            if w >= 0.07:
                ink = INK if SERIES[i] in ("#eda100",) else "#ffffff"
                ax.text(l + w / 2, yy, f"{w:.0%}", ha="center", va="center", fontsize=6.5, color=ink)
        left = [l + w for l, w in zip(left, widths)]
    ax.set_yticks(y, labels)
    ax.set_xlim(0, 1)
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
    ax.tick_params(axis="y", length=0, labelcolor=INK2)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("share of attempts, by first failing step")
    ax.legend(ncol=6, loc="lower center", bbox_to_anchor=(0.42, 1.0), fontsize=6.5, handlelength=1, columnspacing=1)
    fig.tight_layout(pad=0.3)
    fig.savefig(OUT / "figs/failure_steps.pdf")
    plt.close(fig)


if __name__ == "__main__":
    (OUT / "figs").mkdir(exist_ok=True)
    (OUT / "data").mkdir(exist_ok=True)
    cost_accuracy(performance())
    failure_figure(failure_steps())
    print("wrote figs/cost_accuracy.pdf, figs/failure_steps.pdf, data/failure_steps.csv")
