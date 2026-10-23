"""Pilot report: throughput, tokens per call, and the projected GPU time of the full experiment."""

import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import fmean, median

from transpile_study.pilot.components.bench import bench_sort_key, bench_table
from transpile_study.pilot.components.projection import (
    bootstrap_total,
    project_total,
)
from transpile_study.shared.caps import simulate_cap

KIND_ORDER = ["C0", "S1", "B", "BO"]
KIND_NAMES = {"C0": "C0 direct C++", "S1": "stage-1 Python", "B": "B translation", "BO": "B-oracle translation"}
LENGTH_BUCKETS = [(0, 1024), (1024, 4096), (4096, 8192), (8192, 16384), (16384, 10**9)]

# Design doc §8 assumptions, for comparison.
ASSUMED = {"tokens_per_thinking_call": 2000, "decode_tps": 80, "gpu_hours_3x3": 60}


def per_task_seconds(calls: list[dict], configs: list[str], seconds=lambda c: c["wall_s"]) -> list[tuple[str, float]]:
    """(dataset, GPU seconds) per sampled task, summed over every LLM call in the given configurations."""
    totals: dict[str, float] = defaultdict(float)
    source = {}
    for c in calls:
        if c["config"] in configs:
            totals[c["task_id"]] += seconds(c)
            source[c["task_id"]] = c["source"]
    return [(source[t], totals[t]) for t in sorted(totals)]


def _p(values: list[float], q: float) -> float:
    """Nearest-rank percentile."""
    s = sorted(values)
    return s[min(len(s) - 1, max(0, round(q * len(s) + 0.5) - 1))]


def _rate(tokens: float, ms: float) -> float:
    return tokens / (ms / 1000) if ms else 0.0


def _h(seconds: float) -> str:
    return f"{seconds / 3600:,.1f}"


def _table(header: list[str], rows: list[list]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join(" :--- " if i == 0 else " ---: " for i in range(len(header))) + "|"]
    lines += ["| " + " | ".join(str(x) for x in row) + " |" for row in rows]
    return "\n".join(lines)


def _load(run_dir: Path):
    calls = [json.loads(line) for line in (run_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines() if line]
    sample = json.loads((run_dir / "sample.json").read_text())
    manifest = json.loads((run_dir / "manifest.json").read_text())
    bench_path = run_dir / "bench.json"
    bench = json.loads(bench_path.read_text()) if bench_path.exists() else None
    return calls, sample, manifest, bench


def write_report(run_dir: Path, cfg: dict) -> None:
    calls, sample, manifest, bench = _load(run_dir)
    configs = list(cfg["configurations"])
    sizes = sample["kept_sizes"]
    n_tasks_full = sum(sizes.values())
    sampled = sorted({c["task_id"] for c in calls})
    n_boot = cfg["projection"]["bootstrap"]
    run_counts = cfg["projection"]["runs"]
    out = []
    summary: dict = {"run_dir": str(run_dir), "calls": len(calls), "tasks_sampled": len(sampled), "full_task_count": n_tasks_full}

    # ---- projection ---------------------------------------------------------------------------
    proj_rows = []
    per_config = {}
    for c in configs:
        rows = per_task_seconds(calls, [c])
        point = project_total(rows, sizes)
        lo, hi = bootstrap_total(rows, sizes, n_boot=n_boot)
        per_config[c] = {"hours_per_run": point / 3600, "range": [lo / 3600, hi / 3600]}
        proj_rows.append([c, f"{_h(point)} ({_h(lo)}–{_h(hi)})"] + [_h(point * r) for r in run_counts])
    all_rows = per_task_seconds(calls, configs)
    point = project_total(all_rows, sizes)
    lo, hi = bootstrap_total(all_rows, sizes, n_boot=n_boot)
    proj_rows.append(["**all three**", f"**{_h(point)}** ({_h(lo)}–{_h(hi)})"]
                     + [f"**{_h(point * r)}** ({_h(lo * r)}–{_h(hi * r)})" for r in run_counts])
    summary["projection"] = {
        "per_config": per_config,
        "hours_per_run_all_configs": point / 3600,
        "range_per_run": [lo / 3600, hi / 3600],
        **{f"hours_{r}_runs": point * r / 3600 for r in run_counts},
    }

    gen = [c for c in calls if c["completion_tokens"]]
    decode_tps = _rate(sum(c["completion_tokens"] for c in gen), sum(c["predicted_ms"] for c in gen))
    prefill_tps = _rate(sum(c["prompt_tokens"] for c in calls), sum(c["prompt_ms"] for c in calls))
    summary["decode_tps"] = decode_tps
    summary["prefill_tps"] = prefill_tps

    m = manifest["model"]
    out.append(f"# Pilot report: {run_dir.name}\n")
    out.append(
        f"Generated {datetime.now(timezone.utc).isoformat(timespec='minutes')} from `{run_dir}/calls.jsonl`. "
        f"Model `{Path(m['resolved_path']).name}` ({m['quantization']}), {manifest['llama_version'].splitlines()[0]}, "
        f"{manifest['gpu_idle']['name']}. {len(sampled)} sampled tasks "
        f"({', '.join(f'{v} {k}' for k, v in Counter(c['source'] for c in calls if c['kind'] == 'C0' and c['config'] == configs[0]).items())}), "
        f"{len(calls)} LLM calls, one run.\n"
    )

    out.append("## Headline\n")
    out.append(
        f"- **Full experiment, GPU time:** about **{_h(point * run_counts[0])} h** for {len(configs)} configurations × "
        f"{run_counts[0]} runs (95% range {_h(lo * run_counts[0])}–{_h(hi * run_counts[0])} h)"
        + "".join(f"; **{_h(point * r)} h** for {r} runs" for r in run_counts[1:]) + "."
    )
    out.append(f"- **Decode speed across all pilot calls:** {decode_tps:,.0f} tok/s. **Prefill:** {prefill_tps:,.0f} tok/s.")
    if bench:
        tg = {r["depth"]: r["tps"] for r in bench_table(bench) if r["test"].startswith("tg")}
        out.append("- **Raw decode speed (`llama bench`) by context depth:** "
                   + ", ".join(f"{d // 1024}k: {v:,.0f}" if d else f"empty: {v:,.0f}" for d, v in sorted(tg.items())) + " tok/s.")
    out.append("")

    out.append("## Projected GPU time\n")
    out.append(
        f"Hours of LLM inference, scaled from the sample to all {n_tasks_full} kept tasks "
        f"({sizes['humaneval']} HumanEval, {sizes['mbpp']} MBPP), stratified by dataset. Ranges are 95% bootstrap "
        "intervals over tasks; they cover task-sampling error only. This counts all four LLM call types (C0, stage 1, "
        "B, B-oracle). It does not count RightTyper, py2many, compilation, or tests, which run on the CPU.\n"
    )
    out.append(_table(["configuration", "hours per run (95% range)"] + [f"× {r} runs" for r in run_counts], proj_rows))
    out.append("")

    # ---- throughput ---------------------------------------------------------------------------
    out.append("## Throughput\n")
    if bench:
        table = bench_table(bench)
        tests = sorted({r["test"] for r in table}, key=bench_sort_key)
        depths = sorted({r["depth"] for r in table})
        lookup = {(r["test"], r["depth"]): r for r in table}
        out.append("**`llama bench`** (tok/s, mean ± sd; ppN = prefill of N tokens, tgN = decode of N tokens, "
                   "at the given context depth):\n")
        out.append(_table(["depth"] + tests, [
            [f"{d:,}"] + [f"{lookup[(t, d)]['tps']:,.0f} ± {lookup[(t, d)]['sd']:.0f}" if (t, d) in lookup else "" for t in tests]
            for d in depths
        ]))
        out.append("")
    out.append("**Pilot calls** (aggregate rate = total tokens / total time):\n")
    rows = []
    for c in configs:
        cc = [x for x in calls if x["config"] == c]
        per_call = [_rate(x["completion_tokens"], x["predicted_ms"]) for x in cc if x["completion_tokens"] > 16]
        rows.append([
            c, len(cc),
            f"{_rate(sum(x['prompt_tokens'] for x in cc), sum(x['prompt_ms'] for x in cc)):,.0f}",
            f"{_rate(sum(x['completion_tokens'] for x in cc), sum(x['predicted_ms'] for x in cc)):,.1f}",
            f"{median(per_call):,.1f}" if per_call else "",
        ])
    out.append(_table(["configuration", "calls", "prefill tok/s", "decode tok/s", "median per-call decode tok/s"], rows))
    out.append("")
    out.append("**Decode speed by completion length** (all calls; longer completions decode at greater depth):\n")
    rows = []
    for lo_b, hi_b in LENGTH_BUCKETS:
        bucket = [x for x in calls if lo_b <= x["completion_tokens"] < hi_b]
        if bucket:
            label = f"{lo_b:,}–{hi_b:,}" if hi_b < 10**9 else f"≥ {lo_b:,}"
            rows.append([label, len(bucket), f"{_rate(sum(x['completion_tokens'] for x in bucket), sum(x['predicted_ms'] for x in bucket)):,.1f}"])
    out.append(_table(["completion tokens", "calls", "decode tok/s"], rows))
    out.append("")

    # ---- tokens per call ----------------------------------------------------------------------
    out.append("## Tokens and time per call\n")
    out.append("Means unless noted. Reasoning tokens are the `<think>` span; output tokens are the visible answer.\n")
    rows = []
    for c in configs:
        for k in KIND_ORDER:
            cc = [x for x in calls if x["config"] == c and x["kind"] == k]
            if not cc:
                continue
            rsn = [x["reasoning_tokens"] for x in cc]
            rows.append([
                c, KIND_NAMES[k], len(cc),
                f"{fmean(x['prompt_tokens'] for x in cc):,.0f}",
                f"{fmean(rsn):,.0f} / {median(rsn):,.0f} / {_p(rsn, 0.9):,.0f} / {max(rsn):,}",
                f"{fmean(x['output_tokens'] for x in cc):,.0f}",
                f"{fmean(x['wall_s'] for x in cc):,.1f}",
                sum(x["truncated"] for x in cc),
                sum(x["extraction"] != "ok" for x in cc),
            ])
    out.append(_table(["configuration", "call", "n", "input", "reasoning mean / median / p90 / max", "output",
                       "seconds", "truncated", "extraction failed"], rows))
    out.append("")
    think = [x for x in calls if x["thinking"]]
    if think:
        gen_tokens = [x["completion_tokens"] for x in think]
        summary["thinking_generated_tokens"] = {"mean": fmean(gen_tokens), "median": median(gen_tokens), "p90": _p(gen_tokens, 0.9)}

    # ---- generation cap -----------------------------------------------------------------------
    think_configs = [c for c in configs if cfg["configurations"][c]["thinking"]]
    if think:
        out.append("## Generation cap (thinking calls)\n")
        out.append(
            "What lower caps would do, computed from the traces under the current cap. A call longer than the cap is "
            "cut at its own average decode rate, which makes this slightly high. B calls whose stage 1 would be "
            "truncated are still counted.\n"
        )
        rows = []
        cap_summary = {}
        for cap in cfg["projection"]["caps"]:
            sims = {id(x): simulate_cap(x, cap) for x in think}
            truncated = sum(t for _, t in sims.values())
            prows = per_task_seconds(think, think_configs, seconds=lambda x, sims=sims: sims[id(x)][0])
            hours = project_total(prows, sizes) / 3600
            cap_summary[cap] = {"truncated_share": truncated / len(think), "hours_per_run": hours}
            rows.append([f"{cap:,}", f"{truncated} ({truncated / len(think):.1%})", f"{hours:,.1f}"])
        out.append(_table(["cap", "calls truncated", "thinking hours per run"], rows))
        out.append("")
        summary["caps"] = cap_summary

    # ---- design comparison --------------------------------------------------------------------
    out.append("## Compared with the design doc's assumptions (§8)\n")
    rows = []
    if think:
        gt = summary["thinking_generated_tokens"]
        rows.append(["generated tokens per thinking call", f"~{ASSUMED['tokens_per_thinking_call']:,}",
                     f"mean {gt['mean']:,.0f}, median {gt['median']:,.0f}, p90 {gt['p90']:,.0f}"])
    rows.append(["decode speed", f"~{ASSUMED['decode_tps']} tok/s", f"{decode_tps:,.0f} tok/s"])
    for c in configs:
        rows.append([f"GPU-hours per {c} run", "~16" if cfg["configurations"][c]["thinking"] else "2–3",
                     f"{per_config[c]['hours_per_run']:,.1f}"])
    rows.append([f"GPU-hours, {len(configs)} configurations × 3 runs", f"~{ASSUMED['gpu_hours_3x3']}", f"{point * 3 / 3600:,.1f}"])
    out.append(_table(["quantity", "design doc", "pilot"], rows))
    out.append("")

    # ---- checks -------------------------------------------------------------------------------
    out.append("## Checks\n")
    cached = [x for x in calls if x["cached_tokens"]]
    out.append(f"- **Prompt cache off:** {len(calls) - len(cached)} of {len(calls)} calls had 0 cached prompt tokens"
               + ("." if not cached else f"; {len(cached)} did not (prefill times for those are understated)."))
    ctx = cfg["server"]["ctx_size"]
    peak_ctx = max(x["prompt_tokens"] + x["completion_tokens"] for x in calls)
    out.append(f"- **Context:** the largest prompt + completion was {peak_ctx:,} tokens of the {ctx:,}-token context; "
               f"the largest prompt was {max(x['prompt_tokens'] for x in calls):,} tokens.")
    loaded = manifest.get("gpu_server_loaded", [{}])[0]
    mem = [x["gpu"]["memory.used"] for x in calls if isinstance(x["gpu"].get("memory.used"), float)]
    out.append(f"- **GPU memory (whole card, MiB):** {manifest['gpu_idle']['memory.used']:,.0f} idle before the run, "
               f"{loaded.get('memory.used', 0):,.0f} with the server loaded, {max(mem):,.0f} peak during calls, "
               f"of {manifest['gpu_idle']['memory.total']:,.0f}. Model and KV cache fit fully on the GPU "
               f"(`--fit off`, all layers offloaded).")
    temps = [x["gpu"]["temperature.gpu"] for x in calls if isinstance(x["gpu"].get("temperature.gpu"), float)]
    clocks = [x["gpu"]["clocks.sm"] for x in calls if isinstance(x["gpu"].get("clocks.sm"), float)]
    if temps and clocks:
        out.append(f"- **Thermals:** GPU {min(temps):.0f}–{max(temps):.0f} °C, SM clock {min(clocks):,.0f}–{max(clocks):,.0f} MHz "
                   "(sampled after each call).")
    status = Counter((x["kind"], x["extraction"]) for x in calls)
    failures = {k: v for k, v in status.items() if k[1] != "ok"}
    out.append("- **Extraction failures:** " + (", ".join(f"{KIND_NAMES[k]}: {s} × {n}" for (k, s), n in sorted(failures.items()))
                                               if failures else "none") + ".")
    unparsed = [x for x in calls if x["kind"] == "B" and x["input_removed"] and "syntax error" in x["input_removed"][0]]
    out.append(f"- **Stage-1 Python that did not parse** (sent to B without normalization): {len(unparsed)}.")
    out.append("")

    out.append("## Dataset notes\n")
    out.append(f"- {len(sample['type_excluded'])} tasks excluded for `std::any` / `std::optional` signatures (criterion c).")
    out.append(f"- {len(sample['no_reference'])} MBPP tasks excluded because the MBPP reference solution's signature does not "
               "match MultiPL-E's (a parameter dropped or the function renamed), so the harness cannot call it: "
               + ", ".join(f"`{t}`" for t in sample["no_reference"]) + ".")
    out.append(f"- Provisional few-shot tasks, held out: {', '.join(f'`{t}`' for t in sample['few_shot'])}.")
    out.append("")

    out.append("## Not measured by this pilot\n")
    out.append("- Time spent outside the GPU: RightTyper, py2many, compilation, and tests.")
    out.append("- pass@1 and failures after extraction: nothing is compiled or run.")
    out.append("- Run-to-run variation: one run per call.")
    out.append("- Annotation: translation input is normalized but not annotated by RightTyper, so it is a few tokens "
               "shorter than in the main run.")
    out.append("")

    (run_dir / "report.md").write_text("\n".join(out), encoding="utf-8")
    (run_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {run_dir / 'report.md'}")
