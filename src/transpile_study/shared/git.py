"""Git provenance for runs: the checked-out commit, and the freeze main runs start and resume from.

The freeze covers only what can change results (FROZEN_PATHS), so the write-up (README, report/,
proposal/) can be edited and committed while a main run goes on.
"""
from __future__ import annotations

import subprocess

SCRATCH_PREFIXES = ("pilot-", "debug-")   # run ids that may start from uncommitted code
FROZEN_PATHS = ("src", "configs", "prompts", "docker", "harness", "corrections", "data/tasks", "pyproject.toml")
FROZEN_PATHSPECS = [f":(top){path}" for path in FROZEN_PATHS]   # from the repository root, whatever the cwd


def uncommitted_frozen() -> list[str]:
    """The paths in FROZEN_PATHS with uncommitted changes, tracked or untracked."""
    r = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all", "--", *FROZEN_PATHSPECS],
                       capture_output=True, text=True, check=False)
    if r.returncode != 0:
        raise SystemExit(f"git status failed: {r.stderr.strip()}")
    return [line[3:] for line in r.stdout.splitlines() if line.strip()]   # "XY path", relative to the root


def tree_dirty() -> bool:
    return bool(uncommitted_frozen())


def head_commit() -> str:
    """`git rev-parse HEAD`; SystemExit when there is no commit to record (or no repository)."""
    r = subprocess.run(["git", "rev-parse", "--verify", "HEAD"], capture_output=True, text=True, check=False)
    if r.returncode != 0 or not r.stdout.strip():
        raise SystemExit(f"no commit to record (git rev-parse HEAD: {r.stderr.strip()}); commit first")
    return r.stdout.strip()


def git_commit() -> str:
    """The checked-out commit, with "-dirty" when FROZEN_PATHS have uncommitted changes (as recorded in the
    manifest: "-dirty" means what can change results differs from the commit; write-up edits do not count)."""
    return head_commit() + ("-dirty" if tree_dirty() else "")


def frozen_changes(since: str) -> list[str]:
    """The files in FROZEN_PATHS that differ between commit `since` and HEAD."""
    r = subprocess.run(["git", "diff", "--name-only", since, "HEAD", "--", *FROZEN_PATHSPECS],
                       capture_output=True, text=True, check=False)
    if r.returncode != 0:
        raise SystemExit(f"git diff {since} HEAD failed: {r.stderr.strip()}")
    return r.stdout.splitlines()   # relative to the root


def require_clean_tree(run_id: str, allow_dirty: bool) -> None:
    """A main run starts only from committed code and configuration, so its records match a commit."""
    if allow_dirty or run_id.startswith(SCRATCH_PREFIXES):
        return
    if tree_dirty():
        raise SystemExit(f"refusing to start run '{run_id}': uncommitted changes in {', '.join(FROZEN_PATHS)} "
                         "(commit them, or pass --allow-dirty)")
