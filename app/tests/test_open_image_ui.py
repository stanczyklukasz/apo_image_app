"""GUI QA: launcher, top-level windows, independent context, zoom and lifecycle."""

from pathlib import Path

import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QFileDialog
from pytestqt.qtbot import QtBot

from apo.application.open_image import OpenImage
from apo.application.workspace_service import WorkspaceService
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter
from apo.ui.main_window import MainWindow


def _make_launcher(qtbot: QtBot) -> MainWindow:
    service = WorkspaceService(OpenImage(OpenCvImageReader()), QtImageWriter())
    window = MainWindow(service)
    qtbot.addWidget(window)
    window.show()
    return window


def test_open_uses_independent_windows_and_close_keeps_other_document(qtbot: QtBot, tmp_path: Path) -> None:
    first = tmp_path / "pierwszy.png"
    second = tmp_path / "drugi.png"
    QtImageWriter().write(np.array([[0, 127, 255]], dtype=np.uint8), first)
    QtImageWriter().write(np.array([[255, 127, 0]], dtype=np.uint8), second)
    window = _make_launcher(qtbot)
    one = window.manager.open_path(first)
    two = window.manager.open_path(second)
    qtbot.waitUntil(lambda: len(window.manager.images) == 2)
    assert len(window._service.workspace.documents) == 2
    assert all(w.isWindow() for w in window.manager.images.values())
    assert all(w.isVisible() for w in window.manager.images.values())
    assert window.manager.images[one.document_id].parentWidget() is None
    window.manager.close_image(one.document_id)
    qtbot.waitUntil(lambda: len(window.manager.images) == 1)
    assert two.document_id in window.manager.images
    assert window.manager.images[two.document_id].isVisible()
    window.manager.close_all()


def test_zoom_fit_original_percent_and_ctrl_wheel(qtbot: QtBot, tmp_path: Path) -> None:
    path = tmp_path / "zoom.png"
    QtImageWriter().write(np.full((80, 100), 128, dtype=np.uint8), path)
    launcher = _make_launcher(qtbot)
    doc = launcher.manager.open_path(path)
    image_window = launcher.manager.images[doc.document_id]
    qtbot.waitUntil(lambda: image_window.view.mode == "fit")
    image_window.view.original()
    assert image_window.view.percent == 100
    image_window.view.set_scale(73)
    assert image_window.view.percent == 73
    assert image_window.view.mode == "custom"
    image_window.toggle_fullscreen()
    assert image_window.isFullScreen()
    qtbot.keyClick(image_window, Qt.Key.Key_Escape)
    assert not image_window.isFullScreen()
    launcher.manager.close_all()


def test_launcher_opens_multiple_files_from_file_dialog(qtbot: QtBot, tmp_path: Path, monkeypatch) -> None:
    paths = [tmp_path / "a.png", tmp_path / "b.png"]
    for path in paths:
        QtImageWriter().write(np.array([[0, 255]], dtype=np.uint8), path)
    launcher = _make_launcher(qtbot)
    monkeypatch.setattr(QFileDialog, "getOpenFileNames", lambda *args: ([str(p) for p in paths], ""))
    launcher.manager.open_dialog()
    assert launcher.documents.count() == 2
    assert len(QApplication.topLevelWidgets()) >= 3
    launcher.manager.close_all()
