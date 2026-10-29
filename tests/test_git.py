import subprocess
from pathlib import Path

import pytest

from transpile_study.shared.git import (
    FROZEN_PATHS, frozen_changes, head_commit, require_clean_tree, uncommitted_frozen,
)

REPO = Path(__file__).resolve().parents[1]
FILES = {"src/a.py": "v1\n", "configs/experiment.yaml": "v1\n", "README.md": "v1\n",
         "proposal/proposal.tex": "v1\n", "report/notes.md": "v1\n"}


def edit(path: str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text("edited\n")


def test_frozen_paths_are_what_can_change_results():
    assert FROZEN_PATHS == ("src", "configs", "prompts", "docker", "harness", "corrections", "data/tasks",
                            "pyproject.toml")


def test_edits_outside_the_frozen_paths_do_not_block_a_main_run(commit):
    commit(FILES)
    for path in ("README.md", "proposal/proposal.tex", "report/notes.md", "tests/test_new.py",
                 "runs/main/run-1/calls.jsonl", "results/main/summary.md"):
        edit(path)
    require_clean_tree("main", allow_dirty=False)


@pytest.mark.parametrize("path", ["src/a.py", "configs/experiment.yaml", "prompts/new.txt", "data/tasks/tasks.jsonl",
                                  "corrections/references_corrected.yaml", "pyproject.toml"])
def test_edits_in_a_frozen_path_block_a_main_run(commit, path):
    commit(FILES)
    edit(path)
    with pytest.raises(SystemExit, match="uncommitted"):
        require_clean_tree("main", allow_dirty=False)
    require_clean_tree("debug-01", allow_dirty=False)
    require_clean_tree("main", allow_dirty=True)


def test_frozen_changes_names_the_frozen_files_changed_since_a_commit(commit):
    first = commit(FILES)
    commit({"report/notes.md": "v2\n", "proposal/proposal.tex": "v2\n"})
    assert frozen_changes(first) == []
    commit({"src/a.py": "v2\n", "configs/experiment.yaml": "v2\n", "README.md": "v2\n"})
    assert frozen_changes(first) == ["configs/experiment.yaml", "src/a.py"]


def test_frozen_changes_reports_an_unknown_commit(commit):
    commit(FILES)
    with pytest.raises(SystemExit, match="deadbeef"):
        frozen_changes("deadbeef")


def test_untracked_files_in_a_new_frozen_directory_are_named_one_by_one(commit):
    commit(FILES)
    edit("src/newpkg/mod.py")
    edit("src/newpkg/util.py")
    assert uncommitted_frozen() == ["src/newpkg/mod.py", "src/newpkg/util.py"]
    with pytest.raises(SystemExit, match="uncommitted"):
        require_clean_tree("main", allow_dirty=False)


def test_the_freeze_holds_from_a_subdirectory(commit, monkeypatch):
    first = commit(FILES)
    monkeypatch.chdir("report")
    edit("notes.md")
    require_clean_tree("main", allow_dirty=False)
    edit("../src/a.py")
    assert uncommitted_frozen() == ["src/a.py"]
    with pytest.raises(SystemExit, match="uncommitted"):
        require_clean_tree("main", allow_dirty=False)
    commit({"../src/a.py": "v2\n", "notes.md": "v2\n"})
    assert frozen_changes(first) == ["src/a.py"]


def test_head_commit_needs_a_commit(commit):
    with pytest.raises(SystemExit, match="no commit"):
        head_commit()


@pytest.mark.parametrize("path, ignored", [
    ("runs/main/run-1/server.log", True), ("runs/main/server.log", True), ("runs/main/.lock", True),
    ("runs/.gpu.lock", True), ("runs/main/run-1/calls.jsonl", False), ("runs/main/manifest.json", False),
    ("runs/main/control.json", False),
])
def test_gitignore_keeps_logs_and_locks_of_main_runs_out_of_the_repository(path, ignored):
    r = subprocess.run(["git", "check-ignore", "-q", "--no-index", path], cwd=REPO, capture_output=True, check=False)
    assert (r.returncode == 0) == ignored
