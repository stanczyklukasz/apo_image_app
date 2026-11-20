"""Źródłowe testy uproszczonego UI bez zależności PySide6."""

import ast
from pathlib import Path


UI_ROOT = Path(__file__).resolve().parents[1] / "src" / "apo" / "ui"
SOURCE_ROOT = UI_ROOT.parent


def test_no_long_dashes_in_app_source() -> None:
    for source in SOURCE_ROOT.rglob("*.py"):
        contents = source.read_text(encoding="utf-8")
        assert "—" not in contents and "–" not in contents and "−" not in contents, source


def test_no_standalone_threshold_menu() -> None:
    source = (UI_ROOT / "image_window.py").read_text(encoding="utf-8")
    assert 'addMenu("Progowanie")' not in source
    assert '"Histogram i progowanie…"' in source


def test_lab2_info_panel_removed_but_fields_remain() -> None:
    source = (UI_ROOT / "lab2_window.py").read_text(encoding="utf-8")
    ast.parse(source)
    assert "self.help" not in source
    assert "cv2.Canny dopuszczona" not in source
    assert "OpenCV dozwolone" not in source
    assert 'self.kernel_preview' in source
    assert '"saturation": self.saturation.isChecked()' in source
