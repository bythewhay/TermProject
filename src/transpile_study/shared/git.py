"""Git provenance for runs: the checked-out commit, and the freeze main runs start and resume from.

The freeze covers only what can change results (FROZEN_PATHS), so the write-up (README, report/,
proposal/) can be edited and committed while a main run goes on.
"""
from __future__ import annotations

import subprocess

SCRATCH_PREFIXES = ("pilot-", "debug-")   # run ids that may start from uncommitted code
FROZEN_PATHS = ("src", "configs", "prompts", "docker", "harness", "data/tasks", "pyproject.toml")


def tree_dirty() -> bool:
    """Uncommitted changes (tracked or untracked) in FROZEN_PATHS."""
    r = subprocess.run(["git", "status", "--porcelain", "--", *FROZEN_PATHS], capture_output=True, text=True,
                       check=False)
    if r.returncode != 0:
        raise SystemExit(f"git status failed: {r.stderr.strip()}")
    return bool(r.stdout.strip())


def head_commit() -> str:
    """`git rev-parse HEAD`."""
    return subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=False).stdout.strip()


def git_commit() -> str:
    """The checked-out commit, with "-dirty" when FROZEN_PATHS have uncommitted changes."""
    return head_commit() + ("-dirty" if tree_dirty() else "")


def frozen_changes(since: str) -> list[str]:
    """The files in FROZEN_PATHS that differ between commit `since` and HEAD."""
    r = subprocess.run(["git", "diff", "--name-only", since, "HEAD", "--", *FROZEN_PATHS],
                       capture_output=True, text=True, check=False)
    if r.returncode != 0:
        raise SystemExit(f"git diff {since} HEAD failed: {r.stderr.strip()}")
    return r.stdout.split()


def require_clean_tree(run_id: str, allow_dirty: bool) -> None:
    """A main run starts only from committed code and configuration, so its records match a commit."""
    if allow_dirty or run_id.startswith(SCRATCH_PREFIXES):
        return
    if tree_dirty():
        raise SystemExit(f"refusing to start run '{run_id}': uncommitted changes in {', '.join(FROZEN_PATHS)} "
                         "(commit them, or pass --allow-dirty)")
