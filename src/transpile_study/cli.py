"""Command-line entry point: `study <stage> [options]`.

Each stage reads the outputs of earlier stages from runs/<run_id>/ and skips
tasks that already have a result, so stages can be rerun or resumed independently.
"""

import argparse

RUN_STAGES = {
    "evaluate": "Compile and test C++, run Python tests on stage-1 output, static metrics",
    "analyze": "Aggregate results, outcome breakdown, statistical tests, tables and figures",
}


def main() -> None:
    parser = argparse.ArgumentParser(prog="study")
    sub = parser.add_subparsers(dest="stage", required=True)

    p = sub.add_parser("fetch", help="Download pinned upstream benchmarks into data/raw/")
    p.add_argument("--config", default="configs/datasets.yaml")
    p.add_argument("--raw-dir", default="data/raw")
    p.add_argument("--force", action="store_true", help="Re-download even if files exist")

    p = sub.add_parser("dataset", help="Select tasks and build data/tasks/tasks.jsonl + exclusions.csv")
    p.add_argument("--config", default="configs/experiment.yaml")

    p = sub.add_parser("check-harness", help="Compile each harness against a stub and HumanEval-X's solution")
    p.add_argument("--config", default="configs/experiment.yaml")

    p = sub.add_parser("pilot", help="Pilot: llama bench + every LLM call type on a task sample, runtime projection")
    p.add_argument("--config", default="configs/pilot.yaml")
    p.add_argument("--run-id", default="pilot-01", help="Run directory under runs/; rerun the same id to resume")
    p.add_argument("--limit", type=int, help="Use only this many of the sampled tasks (smoke test)")
    p.add_argument("--skip-bench", action="store_true", help="Do not run llama bench")
    p.add_argument("--report-only", action="store_true", help="Rebuild report.md from existing calls")

    for name, help_text in RUN_STAGES.items():
        p = sub.add_parser(name, help=help_text)
        p.add_argument("--config", default="configs/experiment.yaml")
        p.add_argument("--run-id", help="Run directory under runs/ (e.g. pilot-01, 2026-10-20_main)")
        p.add_argument("--model", action="append", help="Limit to these models (default: all in config)")
        p.add_argument("--condition", action="append", help="Limit to these conditions")
        p.add_argument("--task", action="append", help="Limit to these task IDs")

    args = parser.parse_args()

    if args.stage == "fetch":
        from transpile_study.dataset.fetch import fetch

        fetch(args.config, args.raw_dir, args.force)
        return
    if args.stage == "dataset":
        from transpile_study.dataset.select import build_dataset

        from transpile_study.shared.control import StopFlag

        stop = StopFlag()
        stop.install()
        build_dataset(args.config, stop=stop)
        return
    if args.stage == "check-harness":
        from transpile_study.dataset.harness_check import check_harness
        from transpile_study.shared.control import StopFlag

        stop = StopFlag()
        stop.install()
        check_harness(args.config, stop=stop)
        return
    if args.stage == "pilot":
        from transpile_study.pilot.run import run_pilot

        run_pilot(args.config, args.run_id, args.limit, args.skip_bench, args.report_only)
        return
    raise SystemExit(f"stage '{args.stage}' is not implemented yet")


if __name__ == "__main__":
    main()
