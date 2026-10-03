"""Opening from the menu and retaining the document after cancellation or failure."""

from pathlib import Path

import numpy as np
import pytest
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QColor, QImage
from PySide6.QtWidgets import QFileDialog, QLabel, QMdiArea, QMessageBox
from pytestqt.qtbot import QtBot

from apo.application.open_image import OpenImage
from apo.application.workspace_service import WorkspaceService
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter
from apo.ui.document_window import DocumentWindow
from apo.ui.image_view import ImageView
from apo.ui.main_window import MainWindow


@pytest.fixture
def photo_path(tmp_path: Path) -> Path:
    path = tmp_path / "zdjęcie.png"
    image = QImage(3, 2, QImage.Format.Format_RGB888)
    image.fill(QColor(255, 0, 0))
    image.setPixelColor(1, 0, QColor(0, 0, 255))
    assert image.save(str(path))
    return path


@pytest.fixture
def window(qtbot: QtBot) -> MainWindow:
    service = WorkspaceService(OpenImage(OpenCvImageReader()), QtImageWriter())
    window = MainWindow(service)
    qtbot.addWidget(window)
    window.show()
    return window


def choose_file(window: MainWindow, path: str, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(QFileDialog, "getOpenFileNames", lambda *args: ([path] if path else [], ""))
    action = next(action for action in window.findChildren(QAction) if action.text() == "Otwórz…")
    action.trigger()


def test_open_from_menu_displays_pixels(
    window: MainWindow, photo_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    choose_file(window, str(photo_path), monkeypatch)

    assert window.document is not None
    assert window.document.path == photo_path
    assert window.windowTitle() == f"APO — {photo_path.name}"
    assert window.statusBar().currentMessage() == "3 × 2 px"
    view = window.findChild(ImageView)
    assert view is not None
    label = view.findChild(QLabel)
    assert label is not None
    pixmap = label.pixmap()
    assert not pixmap.isNull()
    assert (pixmap.width(), pixmap.height()) == (3, 2)
    assert pixmap.toImage().pixelColor(0, 0) == QColor(255, 0, 0)
    assert pixmap.toImage().pixelColor(1, 0) == QColor(0, 0, 255)


@pytest.mark.parametrize("selection", ["cancel", "bad_file"])
def test_cancel_or_error_keeps_previous_document(
    window: MainWindow,
    photo_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    selection: str,
) -> None:
    choose_file(window, str(photo_path), monkeypatch)
    document = window.document
    title = window.windowTitle()
    messages: list[str] = []
    monkeypatch.setattr(
        QMessageBox, "warning", lambda parent, title, message: messages.append(message)
    )
    path = "" if selection == "cancel" else str(photo_path.with_name("missing.png"))

    choose_file(window, path, monkeypatch)

    assert window.document is document
    assert window.windowTitle() == title
    assert bool(messages) == (selection == "bad_file")


def trigger_action(window: MainWindow, text: str) -> None:
    action = next(action for action in window.findChildren(QAction) if action.text() == text)
    action.trigger()


def test_multiple_open_documents_use_selected_window_as_context(
    window: MainWindow, photo_path: Path, monkeypatch: pytest.MonkeyPatch, qtbot: QtBot
) -> None:
    monkeypatch.setattr(
        QFileDialog, "getOpenFileNames", lambda *args: ([str(photo_path), str(photo_path)], "")
    )
    trigger_action(window, "Otwórz…")
    area = window.centralWidget()
    assert isinstance(area, QMdiArea)
    windows = area.subWindowList()
    assert len(windows) == 2
    assert all(subwindow.isVisible() for subwindow in windows)
    second = window.document
    assert second is not None

    area.setActiveSubWindow(windows[0])
    first = window.document
    assert first is not None
    assert first.document_id != second.document_id
    trigger_action(window, "Duplikuj")

    duplicate = window.document
    assert duplicate is not None
    assert duplicate.document_id not in (first.document_id, second.document_id)
    assert duplicate.path is None
    assert len(area.subWindowList()) == 3
    assert not np.shares_memory(first.pixels, duplicate.pixels)
    np.testing.assert_array_equal(first.pixels, duplicate.pixels)
    trigger_action(window, "Obok siebie")
    assert all(subwindow.isVisible() for subwindow in area.subWindowList())
    second_view = windows[1].widget()
    assert isinstance(second_view, ImageView)
    qtbot.mouseClick(second_view.viewport(), Qt.MouseButton.LeftButton)
    assert window.document is second


def test_save_as_targets_active_document_and_save_reuses_its_new_path(
    window: MainWindow, photo_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    choose_file(window, str(photo_path), monkeypatch)
    first = window.document
    assert first is not None
    choose_file(window, str(photo_path), monkeypatch)
    second = window.document
    assert second is not None
    area = window.centralWidget()
    assert isinstance(area, QMdiArea)
    area.setActiveSubWindow(area.subWindowList()[0])
    target = photo_path.with_name("zapisane.png")
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *args: (str(target), "PNG (*.png)"))

    trigger_action(window, "Zapisz jako…")

    assert first.path == target
    assert second.path == photo_path
    np.testing.assert_array_equal(OpenCvImageReader().read(target), first.pixels)
    first.pixels[0, 0] = [0, 255, 0]
    trigger_action(window, "Zapisz")
    np.testing.assert_array_equal(OpenCvImageReader().read(target), first.pixels)
    assert OpenCvImageReader().read(photo_path)[0, 0].tolist() == [255, 0, 0]


def test_save_unsaved_duplicate_requests_path_and_adds_selected_extension(
    window: MainWindow, photo_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    choose_file(window, str(photo_path), monkeypatch)
    source = window.document
    assert source is not None
    trigger_action(window, "Duplikuj")
    duplicate = window.document
    assert duplicate is not None
    target = photo_path.with_name("kopia")
    monkeypatch.setattr(
        QFileDialog, "getSaveFileName", lambda *args: (str(target), "TIFF (*.tif *.tiff)")
    )

    trigger_action(window, "Zapisz")

    assert duplicate.path == target.with_suffix(".tif")
    assert source.path == photo_path
    assert window.windowTitle() == "APO - kopia.tif"
    np.testing.assert_array_equal(
        OpenCvImageReader().read(target.with_suffix(".tif")), source.pixels
    )


@pytest.mark.parametrize("selection", ["cancel", "bad_path"])
def test_cancel_or_failed_save_keeps_document_identity_and_source_file(
    window: MainWindow, photo_path: Path, monkeypatch: pytest.MonkeyPatch, selection: str
) -> None:
    choose_file(window, str(photo_path), monkeypatch)
    document = window.document
    assert document is not None
    source_bytes = photo_path.read_bytes()
    messages: list[str] = []
    monkeypatch.setattr(QMessageBox, "warning", lambda parent, title, text: messages.append(text))
    target = "" if selection == "cancel" else str(photo_path.parent / "missing" / "output.png")
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *args: (target, "PNG (*.png)"))

    trigger_action(window, "Zapisz jako…")

    assert window.document is document
    assert document.path == photo_path
    assert document.name == photo_path.name
    assert photo_path.read_bytes() == source_bytes
    assert bool(messages) == (selection == "bad_path")


def test_closing_inactive_and_last_document_updates_selection_and_actions(
    window: MainWindow, photo_path: Path, monkeypatch: pytest.MonkeyPatch, qtbot: QtBot
) -> None:
    choose_file(window, str(photo_path), monkeypatch)
    first = window.document
    choose_file(window, str(photo_path), monkeypatch)
    second = window.document
    assert first is not None and second is not None
    area = window.centralWidget()
    assert isinstance(area, QMdiArea)
    first_window = next(
        item
        for item in area.subWindowList()
        if isinstance(item, DocumentWindow) and item.document_id == first.document_id
    )

    first_window.close()

    qtbot.waitUntil(lambda: len(area.subWindowList()) == 1)
    assert window.document is second
    trigger_action(window, "Zamknij obraz")
    qtbot.waitUntil(lambda: len(area.subWindowList()) == 0)
    assert window.document is None
    assert window.windowTitle() == "APO"
    for text in ("Zapisz", "Zapisz jako…", "Duplikuj", "Zamknij obraz"):
        action = next(action for action in window.findChildren(QAction) if action.text() == text)
        assert not action.isEnabled()


def test_closing_active_window_selects_remaining_image(
    window: MainWindow, photo_path: Path, monkeypatch: pytest.MonkeyPatch, qtbot: QtBot
) -> None:
    choose_file(window, str(photo_path), monkeypatch)
    first = window.document
    choose_file(window, str(photo_path), monkeypatch)
    second = window.document
    assert first is not None and second is not None

    trigger_action(window, "Zamknij obraz")

    qtbot.waitUntil(lambda: window.document is first)
    trigger_action(window, "Duplikuj")
    duplicate = window.document
    assert duplicate is not None
    assert duplicate.document_id not in (first.document_id, second.document_id)
    np.testing.assert_array_equal(duplicate.pixels, first.pixels)
