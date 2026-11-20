"""LUT action follows the selected image and exposes all 256 levels."""

from pathlib import Path

import numpy as np
import pytest
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QAbstractItemView, QFileDialog, QLabel, QMdiArea, QTableWidget
from pytestqt.qtbot import QtBot

from apo.algorithms.histogram import count_histogram
from apo.application.open_image import OpenImage
from apo.application.workspace_service import WorkspaceService
from apo.domain.image_document import ImageDocument
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter
from apo.ui.lut_dialog import LutDialog
from apo.ui.main_window import MainWindow


def action(window: MainWindow, text: str) -> QAction:
    return next(item for item in window.findChildren(QAction) if item.text() == text)


def cell_text(table: QTableWidget, row: int, column: int) -> str:
    item = table.item(row, column)
    assert item is not None
    return item.text()


def test_lut_shows_selected_document_and_scrolls_to_last_level(
    qtbot: QtBot, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    gray = np.array([[0, 0], [128, 255]], dtype=np.uint8)
    rgb = np.array([[[255, 0, 0], [0, 128, 255]]], dtype=np.uint8)
    paths = [tmp_path / "gray.png", tmp_path / "rgb.png"]
    writer = QtImageWriter()
    writer.write(gray, paths[0])
    writer.write(rgb, paths[1])
    service = WorkspaceService(OpenImage(OpenCvImageReader()), writer)
    window = MainWindow(service)
    qtbot.addWidget(window)
    window.show()
    lut_action = action(window, "Wyświetl tablicę LUT…")
    assert not lut_action.isEnabled()
    monkeypatch.setattr(
        QFileDialog, "getOpenFileNames", lambda *args: ([str(p) for p in paths], "")
    )
    action(window, "Otwórz…").trigger()
    area = window.centralWidget()
    assert isinstance(area, QMdiArea)
    windows = area.subWindowList()
    displayed: list[str] = []

    def inspect_dialog(dialog: LutDialog) -> int:
        assert window.document is not None
        displayed.append(window.document.name)
        assert dialog.windowTitle() == f"Tablica LUT — {window.document.name}"
        table = dialog.findChild(QTableWidget)
        assert table is not None
        assert table.rowCount() == 256
        assert table.editTriggers() == QAbstractItemView.EditTrigger.NoEditTriggers
        assert cell_text(table, 0, 0) == "0"
        assert cell_text(table, 255, 0) == "255"
        if window.document.name == "gray.png":
            assert table.columnCount() == 2
            assert cell_text(table, 0, 1) == "2"
            assert cell_text(table, 128, 1) == "1"
            assert cell_text(table, 255, 1) == "1"
        else:
            assert table.columnCount() == 4
            headers = [table.horizontalHeaderItem(c) for c in range(4)]
            assert all(header is not None for header in headers)
            assert [header.text() for header in headers if header is not None] == [
                "Poziom",
                "R",
                "G",
                "B",
            ]
            assert [cell_text(table, 0, c) for c in range(1, 4)] == ["1", "1", "1"]
            assert [cell_text(table, 128, c) for c in range(1, 4)] == ["0", "1", "0"]
            assert [cell_text(table, 255, c) for c in range(1, 4)] == ["1", "0", "1"]
        dialog.show()
        qtbot.waitUntil(lambda: table.verticalScrollBar().maximum() > 0)
        table.scrollToBottom()
        last_item = table.item(255, 0)
        assert last_item is not None
        qtbot.waitUntil(lambda: table.visualItemRect(last_item).intersects(table.viewport().rect()))
        dialog.close()
        return 0

    monkeypatch.setattr(LutDialog, "exec", inspect_dialog)
    assert lut_action.isEnabled()
    lut_action.trigger()
    area.setActiveSubWindow(windows[0])
    lut_action.trigger()
    assert displayed == ["rgb.png", "gray.png"]
    assert len(service.workspace.documents) == 2
    np.testing.assert_array_equal(service.workspace.documents[0].pixels, gray)
    np.testing.assert_array_equal(service.workspace.documents[1].pixels, rgb)
    action(window, "Zamknij obraz").trigger()
    action(window, "Zamknij obraz").trigger()
    qtbot.waitUntil(lambda: len(area.subWindowList()) == 0)
    assert not lut_action.isEnabled()


def test_rgba_table_describes_alpha_policy(qtbot: QtBot) -> None:
    pixels = np.array([[[10, 20, 30, 0]]], dtype=np.uint8)
    dialog = LutDialog(ImageDocument(pixels=pixels, title="alfa"), count_histogram(pixels))
    qtbot.addWidget(dialog)
    labels = [label.text() for label in dialog.findChildren(QLabel)]
    assert "Zliczane są wszystkie piksele RGB; kanał alfa jest pomijany." in labels
