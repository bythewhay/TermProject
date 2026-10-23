"""Runs a list of steps inside the sandbox container. Stdlib only.

Invoked as `python3 driver.py /work/spec.json`; writes result.json next to the spec
and uses that directory as the working directory of every step.
"""

import json
import os
import resource
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def _tail(f, limit: int) -> str:
    size = f.seek(0, os.SEEK_END)
    f.seek(max(0, size - limit))
    return f.read().decode("utf-8", errors="replace")


def _run_step(step: dict, cwd: Path, output_limit: int, max_file_bytes: int) -> dict:
    def limit_file_size():
        resource.setrlimit(resource.RLIMIT_FSIZE, (max_file_bytes, max_file_bytes))

    env = {**os.environ, **step.get("env", {})}
    timed_out = False
    # Temp files live outside the work dir so runaway output never counts as a collected file.
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        start = time.perf_counter()
        proc = subprocess.Popen(
            step["argv"], cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err,
            start_new_session=True, preexec_fn=limit_file_size,
        )
        try:
            proc.wait(timeout=step["timeout_s"])
        except subprocess.TimeoutExpired:
            timed_out = True
        finally:
            try:
                os.killpg(proc.pid, signal.SIGKILL)  # the whole group, including stragglers
            except ProcessLookupError:
                pass
            proc.wait()
        seconds = time.perf_counter() - start
        return {
            "name": step["name"],
            "exit_code": None if timed_out else proc.returncode,
            "timed_out": timed_out,
            "seconds": seconds,
            "stdout": _tail(out, output_limit),
            "stderr": _tail(err, output_limit),
        }


def run_spec(spec: dict, cwd: Path) -> dict:
    results = []
    for step in spec["steps"]:
        try:
            result = _run_step(step, cwd, spec["output_limit_bytes"], spec["max_file_bytes"])
        except OSError as e:  # e.g. the executable does not exist
            result = {"name": step["name"], "exit_code": 127, "timed_out": False, "seconds": 0.0,
                      "stdout": "", "stderr": f"{type(e).__name__}: {e}"}
        results.append(result)
        if result["exit_code"] != 0 and step.get("stop_on_failure", True):
            break
    return {"steps": results}


def main() -> None:
    spec_path = Path(sys.argv[1])
    spec = json.loads(spec_path.read_text())
    result = run_spec(spec, spec_path.parent)
    (spec_path.parent / "result.json").write_text(json.dumps(result))


if __name__ == "__main__":
    main()
