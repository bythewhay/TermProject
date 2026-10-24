from pathlib import Path

import pytest

from transpile_study.shared.git import FROZEN_PATHS, frozen_changes, require_clean_tree

FILES = {"src/a.py": "v1\n", "configs/experiment.yaml": "v1\n", "README.md": "v1\n",
         "proposal/proposal.tex": "v1\n", "report/notes.md": "v1\n"}


def edit(path: str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text("edited\n")


def test_frozen_paths_are_what_can_change_results():
    assert FROZEN_PATHS == ("src", "configs", "prompts", "docker", "harness", "data/tasks", "pyproject.toml")


def test_edits_outside_the_frozen_paths_do_not_block_a_main_run(commit):
    commit(FILES)
    for path in ("README.md", "proposal/proposal.tex", "report/notes.md", "tests/test_new.py",
                 "runs/main/run-1/calls.jsonl", "results/main/summary.md"):
        edit(path)
    require_clean_tree("main", allow_dirty=False)


@pytest.mark.parametrize("path", ["src/a.py", "configs/experiment.yaml", "prompts/new.txt", "data/tasks/tasks.jsonl",
                                  "pyproject.toml"])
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
