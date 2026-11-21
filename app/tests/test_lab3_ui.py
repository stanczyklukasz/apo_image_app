"""LAB3 source-bound modal dialog and real worker/result integration."""

from pathlib import Path

import numpy as np
import pytest
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMenu, QWidget
from pytestqt.qtbot import QtBot

from apo.application.open_image import OpenImage
from apo.application.workspace_service import WorkspaceService
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter
from apo.ui.lab3_window import Lab3Window
from apo.ui.main_window import MainWindow


@pytest.fixture
def launcher(qtbot: QtBot) -> MainWindow:
    main = MainWindow(WorkspaceService(OpenImage(OpenCvImageReader()), QtImageWriter()))

    def close_documents(_widget: QWidget) -> None:
        qtbot.waitUntil(lambda: not main.manager.busy, timeout=15000)
        main.manager.close_all()

    qtbot.addWidget(main, before_close_func=close_documents)
    main.show()
    return main


def test_lab3_menu_runs_morphology_on_its_source(
    qtbot: QtBot, tmp_path: Path, launcher: MainWindow
) -> None:
    source_pixels = np.zeros((9, 9), dtype=np.uint8)
    source_pixels[4, 4] = 255
    source_path = tmp_path / "source.png"
    peer_path = tmp_path / "peer.png"
    QtImageWriter().write(source_pixels, source_path)
    QtImageWriter().write(np.full((9, 9), 80, dtype=np.uint8), peer_path)
    main = launcher
    manager = main.manager
    service = manager.service
    source = manager.open_path(source_path)
    peer = manager.open_path(peer_path)
    image = manager.images[source.document_id]
    menu = next(action.menu() for action in image.menuBar().actions() if action.text() == "Lab 3")
    assert isinstance(menu, QMenu)
    menu.actions()[0].trigger()
    dialog = manager.tools[(source.document_id, "lab3")]
    assert isinstance(dialog, Lab3Window)
    assert dialog.isVisible() and dialog.isModal()
    assert dialog.windowModality() == Qt.WindowModality.WindowModal
    assert dialog.parentWidget() is image
    manager.show_lab3(source.document_id)
    assert manager.tools[(source.document_id, "lab3")] is dialog
    dialog.operation.setCurrentIndex(dialog.operation.findData("dilate"))
    dialog.element.setCurrentIndex(dialog.element.findData("cross"))
    assert dialog.kernel_preview.text().splitlines()[1:] == [
        "0 0 1 0 0",
        "0 0 1 0 0",
        "1 1 1 1 1",
        "0 0 1 0 0",
        "0 0 1 0 0",
    ]
    dialog.element.setCurrentIndex(dialog.element.findData("rectangle"))
    assert dialog.kernel_preview.text().splitlines()[1:] == ["1 1 1 1 1"] * 5
    dialog.element.setCurrentIndex(dialog.element.findData("cross"))
    manager.activate_context(peer.document_id)
    qtbot.mouseClick(dialog.apply, Qt.MouseButton.LeftButton)
    qtbot.waitUntil(lambda: len(manager.images) == 3 and not manager.busy, timeout=15000)
    qtbot.waitUntil(lambda: (source.document_id, "lab3") not in manager.tools)
    result = next(
        d
        for d in service.workspace.documents
        if d.document_id not in (source.document_id, peer.document_id)
    )
    expected = np.zeros((9, 9), dtype=np.uint8)
    expected[2:7, 4] = 255
    expected[4, 2:7] = 255
    np.testing.assert_array_equal(result.pixels, expected)
    np.testing.assert_array_equal(source.pixels, source_pixels)
    np.testing.assert_array_equal(peer.pixels, np.full((9, 9), 80, dtype=np.uint8))
    assert "Dylacja" in result.name and "Krzyż" in result.name
    manager.show_lab3(source.document_id)
    reopened = manager.tools[(source.document_id, "lab3")]
    reopened.close()
    qtbot.waitUntil(lambda: (source.document_id, "lab3") not in manager.tools)
    assert source.document_id in manager.images
    manager.show_lab3(source.document_id)
    manager.close_image(source.document_id)
    qtbot.waitUntil(lambda: (source.document_id, "lab3") not in manager.tools)
    assert peer.document_id in manager.images
    manager.close_all()


def test_lab3_menu_is_disabled_for_rgb(tmp_path: Path, launcher: MainWindow) -> None:
    path = tmp_path / "rgb.png"
    QtImageWriter().write(np.full((3, 3, 3), [255, 0, 0], dtype=np.uint8), path)
    main = launcher
    doc = main.manager.open_path(path)
    menu = next(
        a.menu()
        for a in main.manager.images[doc.document_id].menuBar().actions()
        if a.text() == "Lab 3"
    )
    assert isinstance(menu, QMenu)
    assert not menu.isEnabled()
    main.manager.close_all()


def test_escape_cancels_without_creating_result(
    qtbot: QtBot, tmp_path: Path, launcher: MainWindow
) -> None:
    path = tmp_path / "gray.png"
    QtImageWriter().write(np.full((9, 9), 80, dtype=np.uint8), path)
    manager = launcher.manager
    source = manager.open_path(path)
    manager.show_lab3(source.document_id)
    dialog = manager.tools[(source.document_id, "lab3")]
    qtbot.keyClick(dialog, Qt.Key.Key_Escape)
    qtbot.waitUntil(lambda: (source.document_id, "lab3") not in manager.tools)
    assert not manager.busy
    assert list(manager.images) == [source.document_id]


def test_closed_source_does_not_receive_pending_worker_result(
    qtbot: QtBot, tmp_path: Path, launcher: MainWindow
) -> None:
    path = tmp_path / "gray.png"
    QtImageWriter().write(np.full((9, 9), 80, dtype=np.uint8), path)
    manager = launcher.manager
    source = manager.open_path(path)
    manager.show_lab3(source.document_id)
    dialog = manager.tools[(source.document_id, "lab3")]
    assert isinstance(dialog, Lab3Window)
    dialog.apply.click()
    # The worker callback is queued: close the source before processing its result.
    manager.close_image(source.document_id)
    qtbot.waitUntil(lambda: not manager.busy)
    qtbot.waitUntil(lambda: (source.document_id, "lab3") not in manager.tools)
    assert not manager.images
    assert not manager.service.workspace.documents
