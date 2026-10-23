"""Raw prefill and decode speed from `llama bench`, at several context depths.

Long thinking traces decode at growing context depth, where attention costs more per token, so
decode speed is measured at depths up to the generation cap.
"""

import json
import subprocess
from pathlib import Path


def bench_command(llama_bin: str, model_path: str, cfg: dict) -> list[str]:
    def join(xs: list) -> str:
        return ",".join(str(x) for x in xs)

    return [
        llama_bin, "bench",
        "-m", model_path,
        "-ngl", "99",
        "-fa", "on",
        "-p", join(cfg["n_prompt"]),
        "-n", str(cfg["n_gen"]),
        "-d", join(cfg["depths"]),
        "-r", str(cfg["repetitions"]),
        "-o", "json",
    ]


def run_bench(llama_bin: str, model_path: str, cfg: dict, out_path: Path) -> list[dict]:
    cmd = bench_command(llama_bin, model_path, cfg)
    print("running:", " ".join(cmd))
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    out_path.with_suffix(".log").write_text(proc.stderr, encoding="utf-8")
    if proc.returncode != 0:
        raise RuntimeError(f"llama bench failed ({proc.returncode}); see {out_path.with_suffix('.log')}")
    results = json.loads(proc.stdout)
    out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    return results


def bench_table(results: list[dict]) -> list[dict]:
    """One row per (test, depth): e.g. {"test": "tg128", "depth": 8192, "tps": 97.1, "sd": 0.4}."""
    rows = []
    for r in results:
        test = f"pp{r['n_prompt']}" if r["n_prompt"] else f"tg{r['n_gen']}"
        rows.append({"test": test, "depth": r.get("n_depth", 0), "tps": r["avg_ts"], "sd": r["stddev_ts"]})
    return sorted(rows, key=lambda r: (*bench_sort_key(r["test"]), r["depth"]))


def bench_sort_key(test: str) -> tuple[bool, int]:
    """Sort key: prefill tests before decode tests, then by token count (pp512 before pp2048)."""
    return test.startswith("tg"), int(test[2:])
