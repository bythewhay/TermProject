"""Command-line entry point: `study <stage> [options]`.

Each stage reads the outputs of earlier stages from runs/<run_id>/ and skips
tasks that already have a result, so stages can be rerun or resumed independently.
"""

import argparse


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

    p = sub.add_parser("run", help="Execute one run's generation units (LLM calls, RightTyper, py2many), one step at a time")
    p.add_argument("--config", default="configs/experiment.yaml")
    p.add_argument("--run-id", required=True, help="Run directory under runs/ (e.g. main, pilot-02, debug-01); rerun to resume")
    p.add_argument("--run", type=int, help="Run number, written to runs/<run-id>/run-<n>/ (default: pilot-01's flat layout, run 1)")
    p.add_argument("--sample", help="Only the tasks listed in this pilot sample.json")
    p.add_argument("--limit", type=int, help="Only the first N tasks (smoke test)")
    p.add_argument("--allow-dirty", action="store_true", help="Start a main run from uncommitted code")

    p = sub.add_parser("evaluate", help="Compile and test a run's C++, run the stage-1 Python tests")
    p.add_argument("--config", default="configs/experiment.yaml")
    p.add_argument("--path", required=True, help="Run directory, e.g. runs/main/run-1")
    p.add_argument("--redo", action="store_true", help="Archive evals.jsonl and evaluate everything again")
    p.add_argument("--redo-harness-errors", action="store_true",
                   help="Evaluate again only the keys that failed on a known harness error (e.g. the 16 MB file size "
                        "limit), appending to evals.jsonl")

    p = sub.add_parser("header-check", help="Sensitivity check: recompile a run's compile failures with <bits/stdc++.h> first "
                                            "(writes header_check.jsonl; evals.jsonl is untouched)")
    p.add_argument("--config", default="configs/experiment.yaml")
    p.add_argument("--path", required=True, help="Run directory, e.g. runs/main/run-1")
    p.add_argument("--workers", type=int, help="Parallel sandboxes (default: sandbox.evaluate_workers)")
    p.add_argument("--redo-harness-errors", action="store_true",
                   help="Check again only the keys whose check failed on a known harness error, appending")

    p = sub.add_parser("analyze", help="Summary tables and paired-bootstrap comparisons for one or more run directories")
    p.add_argument("--config", default="configs/experiment.yaml")
    p.add_argument("--path", action="append", required=True, help="Run directory, e.g. runs/main/run-1 (repeatable)")
    p.add_argument("--out", required=True, help="Output directory, e.g. results/main")
    p.add_argument("--sample", help="The runs cover only the tasks in this pilot sample.json (for the completeness check)")
    p.add_argument("--limit", type=int, help="The runs cover only the first N tasks (for the completeness check)")
    p.add_argument("--header-fix", action="store_true",
                   help="Lay each run's header_check.jsonl over its evaluations (the study header-check sensitivity check)")

    p = sub.add_parser("classify-failures", help="Why attempts fail on the harness-defect tasks, and the headline metrics without them")
    p.add_argument("--config", default="configs/experiment.yaml")
    p.add_argument("--path", action="append", required=True, help="Run directory, e.g. runs/main/run-1 (repeatable)")
    p.add_argument("--out", required=True, help="Output directory, e.g. results/main")

    p = sub.add_parser("detect", help="Python-draft detections for a run's thinking C0, B and BO calls (CPU-only tokenizer)")
    p.add_argument("--config", default="configs/experiment.yaml")
    p.add_argument("--path", required=True, help="Run directory, e.g. runs/main/run-1")

    p = sub.add_parser("detector-sample", help="Sample traces for hand labeling; writes traces/ and an empty labels.csv")
    p.add_argument("--path", action="append", required=True, help="Run directory (repeatable)")
    p.add_argument("--n", type=int, required=True)
    p.add_argument("--positive-share", type=float, default=0.5, help="Share of detector-positive traces (default 0.5)")
    p.add_argument("--out", required=True, help="Output directory, e.g. taxonomy/detector/dev")
    p.add_argument("--seed", type=int, default=0)

    p = sub.add_parser("detector-label", help="Local page for filling a sample's labels.csv by hand")
    p.add_argument("--dir", required=True, help="Directory `study detector-sample` wrote, e.g. taxonomy/detector/dev")
    p.add_argument("--port", type=int, default=8093)

    p = sub.add_parser("detector-eval", help="Precision and recall of detections.jsonl against a filled labels.csv")
    p.add_argument("--labels", required=True)
    p.add_argument("--path", action="append", required=True, help="Run directory (repeatable)")

    p = sub.add_parser("start", help="Run → evaluate for each run, then analyze, in the background")
    p.add_argument("--config", default="configs/experiment.yaml")
    p.add_argument("--run-id", required=True, help="Run directory under runs/ (e.g. main, debug-02)")
    p.add_argument("--runs", help="Run numbers, e.g. 1-3 or 1,3 (default: 1 to the config's runs)")
    p.add_argument("--sample", help="Only the tasks listed in this pilot sample.json")
    p.add_argument("--limit", type=int, help="Only the first N tasks (smoke test)")
    p.add_argument("--foreground", action="store_true", help="Walk the pipeline in this process (what start launches)")

    p = sub.add_parser("stop", help="Stop a started run after its step in flight")
    p.add_argument("--run-id", required=True)
    p.add_argument("--now", action="store_true", help="Kill it at once, with its llama server and containers")

    p = sub.add_parser("resume", help="Relaunch a stopped, failed or died run with its saved command")
    p.add_argument("--run-id", required=True)

    p = sub.add_parser("status", help="A run's process state and progress; without --run-id, every started run")
    p.add_argument("--run-id")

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
    if args.stage == "run":
        from transpile_study.run.orchestrate import run_main
        from transpile_study.shared.control import LockHeld, StopFlag, run_lock

        stop = StopFlag()
        stop.install()
        try:
            with run_lock(args.run_id):
                status = run_main(args.config, args.run_id, args.run, args.sample, args.limit, args.allow_dirty, stop)
        except LockHeld as e:   # another process holds this run id, or the GPU
            raise SystemExit(str(e)) from None
        print(f"run {status}" + ("; rerun the same command to resume" if status == "stopped" else ""))
        return
    if args.stage == "evaluate":
        from pathlib import Path

        from transpile_study.evaluate.stage import evaluate_run
        from transpile_study.shared.control import LockHeld, StopFlag, run_lock
        from transpile_study.shared.records import run_id_of

        stop = StopFlag()
        stop.install()
        try:
            with run_lock(run_id_of(Path(args.path))):
                if args.redo_harness_errors:
                    if args.redo:
                        raise SystemExit("--redo and --redo-harness-errors are exclusive")
                    status = evaluate_run(args.config, Path(args.path), False, stop, harness_errors_only=True)
                else:
                    status = evaluate_run(args.config, Path(args.path), args.redo, stop)
        except LockHeld as e:
            raise SystemExit(str(e)) from None
        if status == "incomplete":
            raise SystemExit(f"evaluate incomplete: {getattr(status, 'failed', 'some')} evaluations failed and stay "
                             "unrecorded; rerun the same command to retry them")
        print(f"evaluate {status}" + ("; rerun the same command to resume" if status == "stopped" else ""))
        return
    if args.stage == "header-check":
        from pathlib import Path

        from transpile_study.evaluate.header_check import header_check_run
        from transpile_study.shared.control import StopFlag

        stop = StopFlag()
        stop.install()
        status = header_check_run(args.config, Path(args.path), args.workers, stop,
                                  harness_errors_only=args.redo_harness_errors)
        if status == "incomplete":
            raise SystemExit("header-check incomplete: some checks failed and stay unrecorded; rerun to retry them")
        print(f"header-check {status}" + ("; rerun the same command to resume" if status == "stopped" else ""))
        return
    if args.stage == "analyze":
        from pathlib import Path

        from transpile_study.analysis.report import write_analysis

        write_analysis(args.config, [Path(p) for p in args.path], Path(args.out), args.sample, args.limit,
                       header_fix=args.header_fix)
        print(f"wrote {args.out}/summary.md")
        return
    if args.stage == "classify-failures":
        from pathlib import Path

        from transpile_study.analysis.classify import classify_failures

        classify_failures(args.config, [Path(p) for p in args.path], Path(args.out))
        print(f"wrote {args.out}/untestable.md")
        return
    if args.stage == "detect":
        from pathlib import Path

        from transpile_study.detect.stage import detect_run
        from transpile_study.shared.control import StopFlag

        stop = StopFlag()
        stop.install()
        detect_run(args.config, Path(args.path), stop)
        print(f"wrote {args.path}/detections.jsonl" + ("; rerun to resume" if stop.is_set() else ""))
        return
    if args.stage == "detector-sample":
        from pathlib import Path

        from transpile_study.detect.labels import sample_for_labeling

        sample_for_labeling([Path(p) for p in args.path], args.n, args.positive_share, args.seed, Path(args.out))
        print(f"wrote {args.out}/labels.csv, {args.out}/traces/ and {args.out}/prompts/")
        return
    if args.stage == "detector-label":
        from pathlib import Path

        from transpile_study.detect.labeler import serve

        serve(Path(args.dir), args.port)
        return
    if args.stage == "detector-eval":
        from pathlib import Path

        from transpile_study.detect.labels import evaluate_labels

        res = evaluate_labels(Path(args.labels), [Path(p) for p in args.path])
        print(f"n={res['n']} precision={res['precision']:.3f} recall={res['recall']:.3f}")
        return
    if args.stage in ("start", "stop", "resume", "status"):
        from transpile_study.control import commands

        if args.stage == "start":
            runs = commands.parse_runs(args.runs) if args.runs else None
            commands.start(args.config, args.run_id, runs, args.sample, args.limit, args.foreground)
        elif args.stage == "stop":
            commands.stop(args.run_id, args.now)
        elif args.stage == "resume":
            commands.resume(args.run_id)
        else:
            commands.status(args.run_id)
        return
    raise SystemExit(f"stage '{args.stage}' is not implemented yet")


if __name__ == "__main__":
    main()
