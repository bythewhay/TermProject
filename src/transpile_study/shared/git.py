"""Git provenance for runs: the checked-out commit, and the clean-tree check main runs start from."""
from __future__ import annotations

import subprocess

SCRATCH_PREFIXES = ("pilot-", "debug-")   # run ids that may start from uncommitted code


def tree_dirty() -> bool:
    """Uncommitted changes outside runs/ and results/, whose outputs are committed as runs finish."""
    r = subprocess.run(["git", "status", "--porcelain", "--", ".", ":!runs", ":!results"],
                       capture_output=True, text=True, check=False)
    if r.returncode != 0:
        raise SystemExit(f"git status failed: {r.stderr.strip()}")
    return bool(r.stdout.strip())


def head_commit() -> str:
    """`git rev-parse HEAD`."""
    return subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=False).stdout.strip()


def git_commit() -> str:
    """The checked-out commit, with "-dirty" when the tree has uncommitted changes."""
    return head_commit() + ("-dirty" if tree_dirty() else "")


def require_clean_tree(run_id: str, allow_dirty: bool) -> None:
    """A main run starts only from committed code, so its records match a commit."""
    if allow_dirty or run_id.startswith(SCRATCH_PREFIXES):
        return
    if tree_dirty():
        raise SystemExit(f"refusing to start run '{run_id}': uncommitted changes outside runs/ and results/ "
                         "(commit them, or pass --allow-dirty)")
