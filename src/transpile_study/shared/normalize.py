"""AST round-trip normalization of Python translator input (design doc §4.4).

Strips docstrings and comments, `if __name__ == "__main__":` blocks, and top-level statements
other than imports, definitions and constant assignments. Every removal is logged.
"""

import ast

_KEEP = (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


def _is_docstring(node: ast.stmt) -> bool:
    return isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)


def _is_main_guard(node: ast.stmt) -> bool:
    test = node.test if isinstance(node, ast.If) else None
    return (
        isinstance(test, ast.Compare)
        and isinstance(test.left, ast.Name)
        and test.left.id == "__name__"
        and any(isinstance(c, ast.Constant) and c.value == "__main__" for c in test.comparators)
    )


def _is_constant_assignment(node: ast.stmt) -> bool:
    if isinstance(node, ast.Assign):
        return all(isinstance(t, ast.Name) for t in node.targets)
    if isinstance(node, ast.AnnAssign):
        return isinstance(node.target, ast.Name) and node.value is not None
    return False


def _strip_docstrings(tree: ast.Module, removed: list[str]) -> None:
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        if node.body and _is_docstring(node.body[0]):
            where = "module" if isinstance(node, ast.Module) else f"{node.name}()"
            removed.append(f"docstring of {where} (line {node.body[0].lineno})")
            # A function or class needs a body; a module does not.
            node.body = node.body[1:] or ([] if isinstance(node, ast.Module) else [ast.Pass()])


def normalize_python(source: str) -> tuple[str, list[str]]:
    """Return (normalized source, removal log). Unparseable source is returned unchanged."""
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        return source, [f"syntax error, not normalized: {e.msg} (line {e.lineno})"]

    removed: list[str] = []
    _strip_docstrings(tree, removed)

    kept = []
    for node in tree.body:
        if isinstance(node, _KEEP) or _is_constant_assignment(node):
            kept.append(node)
        elif _is_main_guard(node):
            removed.append(f"__main__ block (line {node.lineno})")
        else:
            removed.append(f"top-level {type(node).__name__} (line {node.lineno})")
    tree.body = kept
    return ast.unparse(tree), removed
