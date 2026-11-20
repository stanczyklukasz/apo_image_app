"""Bez PySide6: literalny test ochrony oryginalnego napisu „O programie”."""

import ast
import hashlib
from pathlib import Path


ABOUT_HASH = "ad9a82b46430cc762761ae6f2f48929494879ce71e7e5e227fbd718d330acb0a"


def test_about_dialog_literal_is_byte_for_byte_unchanged() -> None:
    source = Path(__file__).resolve().parents[1] / "src" / "apo" / "ui" / "main_window.py"
    tree = ast.parse(source.read_text(encoding="utf-8"))
    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef) and node.name == "_show_about"]
    assert len(functions) == 1
    call = functions[0].body[0].value
    assert isinstance(call, ast.Call)
    assert ast.literal_eval(call.args[1]) == "O programie"
    content = ast.literal_eval(call.args[2])
    assert hashlib.sha256(content.encode("utf-8")).hexdigest() == ABOUT_HASH
