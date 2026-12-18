"""Statyczny test kontraktu GUI LAB 2, także bez zainstalowanego PySide6."""

import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "src" / "apo" / "ui"


def test_lab2_w2_operator_picker_and_window_manager_dispatch() -> None:
    module = ast.parse((ROOT / "lab2_window.py").read_text(encoding="utf-8"))
    dialog = next(
        node for node in module.body if isinstance(node, ast.ClassDef) and node.name == "Lab2Window"
    )
    choices = next(
        ast.literal_eval(target.value)
        for target in dialog.body
        if isinstance(target, ast.Assign)
        and any(isinstance(name, ast.Name) and name.id == "OPERATIONS" for name in target.targets)
    )
    keys = [key for _, key in choices]
    assert len(keys) == len(set(keys)) == 17
    assert {"smooth", "sharpen", "kirsch", "sobel"}.issubset(keys)
    assert "filter" not in keys and "sobel_gradient" not in keys

    manager = ast.parse((ROOT / "window_manager.py").read_text(encoding="utf-8"))
    method = next(
        node
        for node in ast.walk(manager)
        if isinstance(node, ast.FunctionDef) and node.name == "_on_lab2_request"
    )
    invoked = {
        node.func.id
        for node in ast.walk(method)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    invoked.update(
        node.args[0].id
        for node in ast.walk(method)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "partial"
        and node.args
        and isinstance(node.args[0], ast.Name)
    )
    assert {"smoothing_filter", "sharpen_filter", "kirsch_filter", "sobel_filter"} <= invoked
