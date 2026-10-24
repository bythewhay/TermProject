"""The code layout rule: a stage's components/ serve only that stage; shared code lives in shared/."""
import ast
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1] / "src" / "transpile_study"


def imports(path: Path) -> list[str]:
    return [node.module for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
            if isinstance(node, ast.ImportFrom) and node.module and node.level == 0]


def test_no_stage_imports_another_stages_components():
    wrong = []
    for path in sorted(PACKAGE.rglob("*.py")):
        rel = path.relative_to(PACKAGE)
        own = rel.parts[0] if len(rel.parts) > 1 else None
        for module in imports(path):
            parts = module.split(".")
            if len(parts) > 2 and parts[0] == "transpile_study" and parts[2] == "components" and parts[1] != own:
                wrong.append(f"{rel} imports {module}")
    assert wrong == []


def test_shared_imports_no_stage():
    stages = {p.name for p in PACKAGE.iterdir() if (p / "__init__.py").exists()} - {"shared"}
    wrong = []
    for path in sorted((PACKAGE / "shared").rglob("*.py")):
        for module in imports(path):
            parts = module.split(".")
            if parts[0] == "transpile_study" and len(parts) > 1 and parts[1] in stages:
                wrong.append(f"{path.relative_to(PACKAGE)} imports {module}")
    assert wrong == []
