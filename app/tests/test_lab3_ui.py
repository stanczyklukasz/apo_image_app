"""LAB3 tools bound to their source documents with real worker integration."""

from pathlib import Path

import numpy as np
import pytest
from PySide6.QtCore import QPointF, Qt
from PySide6.QtWidgets import QFileDialog, QMenu, QMessageBox, QWidget
from pytestqt.qtbot import QtBot

from apo.application.open_image import OpenImage
from apo.application.workspace_service import WorkspaceService
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter
from apo.ui.adaptive_threshold_window import AdaptiveThresholdWindow
from apo.ui.grabcut_window import GrabCutWindow
from apo.ui.histogram_window import HistogramWindow
from apo.ui.lab3_window import Lab3Window
from apo.ui.main_window import MainWindow
from apo.ui.operations_window import OperationsWindow
from apo.ui.threshold_range_window import ThresholdRangeWindow


@pytest.fixture
def launcher(qtbot: QtBot) -> MainWindow:
    main = MainWindow(WorkspaceService(OpenImage(OpenCvImageReader()), QtImageWriter()))

    def close_documents(_widget: QWidget) -> None:
        qtbot.waitUntil(lambda: not main.manager.busy, timeout=15000)
        main.manager.close_all()

    qtbot.addWidget(main, before_close_func=close_documents)
    main.show()
    return main


def test_lab3_stretch_validates_bounds_and_saves_source_bound_result(
    qtbot: QtBot, tmp_path: Path, launcher: MainWindow, monkeypatch: pytest.MonkeyPatch
) -> None:
    manager = launcher.manager
    workspace = manager.service.workspace
    source_path = tmp_path / "source.png"
    peer_path = tmp_path / "peer.png"
    pixels = np.array([[0, 80, 100, 120, 250]], dtype=np.uint8)
    QtImageWriter().write(pixels, source_path)
    QtImageWriter().write(np.full_like(pixels, 80), peer_path)
    source = manager.open_path(source_path)
    peer = manager.open_path(peer_path)

    image = manager.images[source.document_id]
    menu = next(
        action.menu() for action in image.menuBar().actions() if action.text() == "Segmentacja"
    )
    assert isinstance(menu, QMenu)
    stretch = next(
        action for action in menu.actions() if action.text() == "Rozciąganie między zakresami…"
    )
    stretch.trigger()
    dialog = manager.tools[(source.document_id, "lab3_stretch")]
    assert isinstance(dialog, OperationsWindow)
    assert dialog.isVisible() and not dialog.isModal()
    assert not dialog.auto.isVisible() and not dialog.operation.isVisible()
    for field in (dialog.source_min, dialog.source_max, dialog.target_min, dialog.target_max):
        assert field.isVisible() and field.isEnabled()
        assert (field.minimum(), field.maximum()) == (0, 255)

    dialog.source_min.setValue(120)
    dialog.source_max.setValue(120)
    assert not dialog.apply.isEnabled() and "źródła" in dialog.note.text()
    dialog.source_min.setValue(80)
    dialog.target_min.setValue(110)
    dialog.target_max.setValue(10)
    assert not dialog.apply.isEnabled() and "wyniku" in dialog.note.text()
    dialog.apply.click()
    assert not manager.busy and len(manager.images) == 2
    dialog.target_min.setValue(10)
    dialog.target_max.setValue(110)
    assert dialog.apply.isEnabled() and not dialog.note.isVisible()
    stretch.trigger()
    assert manager.tools[(source.document_id, "lab3_stretch")] is dialog

    manager.activate_context(peer.document_id)
    dialog.apply.click()
    qtbot.waitUntil(lambda: len(manager.images) == 3 and not manager.busy, timeout=15000)
    result = workspace.active_document
    assert result is not None and result.name == "source.png - rozciąganie liniowe"
    expected = [[10, 10, 60, 110, 110]]
    np.testing.assert_array_equal(result.pixels, expected)
    np.testing.assert_array_equal(source.pixels, pixels)

    for document, minimum in ((source, 0), (result, 10)):
        manager.show_histogram(document.document_id)
        histogram = manager.tools[(document.document_id, "histogram")]
        assert isinstance(histogram, HistogramWindow)
        assert histogram.isVisible() and f"min: {minimum}  |" in histogram.stats_label.text()

    output = tmp_path / "result.png"
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *_: (str(output), "PNG (*.png)"))
    manager.save_as(result.document_id)
    np.testing.assert_array_equal(OpenCvImageReader().read(output), expected)


def test_lab3_threshold_range_updates_histogram_and_saves_source_bound_mask(
    qtbot: QtBot, tmp_path: Path, launcher: MainWindow, monkeypatch: pytest.MonkeyPatch
) -> None:
    manager = launcher.manager
    pixels = np.array([[79, 80, 120, 121]], dtype=np.uint8)
    source_path = tmp_path / "source.png"
    peer_path = tmp_path / "peer.png"
    QtImageWriter().write(pixels, source_path)
    QtImageWriter().write(np.full_like(pixels, 80), peer_path)
    source = manager.open_path(source_path)
    peer = manager.open_path(peer_path)

    image = manager.images[source.document_id]
    menu = next(
        action.menu() for action in image.menuBar().actions() if action.text() == "Segmentacja"
    )
    assert isinstance(menu, QMenu)
    threshold = next(
        action for action in menu.actions() if action.text() == "Progowanie dwoma progami…"
    )
    threshold.trigger()
    dialog = manager.tools[(source.document_id, "threshold_range")]
    assert isinstance(dialog, ThresholdRangeWindow)
    assert dialog.isVisible() and not dialog.isModal() and dialog.plot.isVisible()
    initial_plot = dialog.plot.grab().toImage()

    dialog.lower_spin.setValue(120)
    dialog.upper_spin.setValue(80)
    assert dialog.validation.isVisible() and not dialog.apply.isEnabled()
    dialog.apply.click()
    assert not manager.busy and len(manager.images) == 2
    dialog.lower_spin.setValue(80)
    assert dialog.apply.isEnabled()  # A single brightness level is a valid interval.
    dialog.upper_spin.setValue(120)
    assert not dialog.validation.isVisible()
    assert dialog.plot.grab().toImage() != initial_plot

    threshold.trigger()
    assert manager.tools[(source.document_id, "threshold_range")] is dialog
    manager.activate_context(peer.document_id)
    dialog.apply.click()
    qtbot.waitUntil(lambda: len(manager.images) == 3 and not manager.busy, timeout=15000)
    result = manager.service.workspace.active_document
    assert result is not None and result.name == "source.png - progowanie dwoma progami 80-120"
    expected = [[0, 255, 255, 0]]
    np.testing.assert_array_equal(result.pixels, expected)
    np.testing.assert_array_equal(source.pixels, pixels)

    output = tmp_path / "mask.png"
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *_: (str(output), "PNG (*.png)"))
    manager.save_as(result.document_id)
    np.testing.assert_array_equal(OpenCvImageReader().read(output), expected)


def test_lab3_otsu_keeps_each_threshold_with_its_source_and_saved_mask(
    qtbot: QtBot, tmp_path: Path, launcher: MainWindow, monkeypatch: pytest.MonkeyPatch
) -> None:
    manager = launcher.manager
    writer = QtImageWriter()
    first_path, second_path = tmp_path / "first.png", tmp_path / "second.png"
    first_pixels = np.array([[20, 20, 200, 200]], dtype=np.uint8)
    second_pixels = np.array([[210, 30, 210, 30]], dtype=np.uint8)
    writer.write(first_pixels, first_path)
    writer.write(second_pixels, second_path)
    first = manager.open_path(first_path)
    second = manager.open_path(second_path)

    for source, other in ((first, second), (second, first)):
        manager.activate_context(other.document_id)
        image = manager.images[source.document_id]
        menu = next(
            action.menu() for action in image.menuBar().actions() if action.text() == "Segmentacja"
        )
        assert isinstance(menu, QMenu)
        next(action for action in menu.actions() if action.text() == "Progowanie Otsu").trigger()

    assert not manager.tools
    qtbot.waitUntil(lambda: len(manager.images) == 4 and not manager.busy, timeout=15000)
    documents = {doc.name: doc for doc in manager.service.workspace.documents}
    first_mask = documents["first.png - progowanie Otsu t=20"]
    second_mask = documents["second.png - progowanie Otsu t=30"]
    np.testing.assert_array_equal(first_mask.pixels, [[0, 0, 255, 255]])
    np.testing.assert_array_equal(second_mask.pixels, [[255, 0, 255, 0]])
    np.testing.assert_array_equal(first.pixels, first_pixels)
    np.testing.assert_array_equal(second.pixels, second_pixels)

    output = tmp_path / "otsu.png"
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *_: (str(output), "PNG (*.png)"))
    manager.save_as(first_mask.document_id)
    np.testing.assert_array_equal(OpenCvImageReader().read(output), [[0, 0, 255, 255]])


def test_lab3_adaptive_threshold_uses_form_parameters_and_saves_source_bound_mask(
    qtbot: QtBot, tmp_path: Path, launcher: MainWindow, monkeypatch: pytest.MonkeyPatch
) -> None:
    manager = launcher.manager
    source_path, peer_path = tmp_path / "source.png", tmp_path / "peer.png"
    pixels = np.array([[0, 160, 0], [160, 100, 160], [0, 160, 0]], dtype=np.uint8)
    writer = QtImageWriter()
    writer.write(pixels, source_path)
    writer.write(np.zeros_like(pixels), peer_path)
    source = manager.open_path(source_path)
    peer = manager.open_path(peer_path)

    image = manager.images[source.document_id]
    menu = next(
        action.menu() for action in image.menuBar().actions() if action.text() == "Segmentacja"
    )
    assert isinstance(menu, QMenu)
    action = next(option for option in menu.actions() if option.text() == "Progowanie adaptacyjne…")
    action.trigger()
    dialog = manager.tools[(source.document_id, "adaptive_threshold")]
    assert isinstance(dialog, AdaptiveThresholdWindow)
    assert dialog.isVisible() and not dialog.isModal()
    assert dialog.block_size.value() == 11 and dialog.c.value() == 5

    dialog.block_size.setValue(4)
    assert dialog.validation.isVisible() and not dialog.apply.isEnabled()
    dialog.block_size.setValue(3)
    assert not dialog.validation.isVisible() and dialog.apply.isEnabled()
    dialog.method.setCurrentIndex(dialog.method.findData("gaussian"))
    dialog.c.setValue(0)
    dialog.inverse.setChecked(True)
    manager.activate_context(peer.document_id)
    dialog.apply.click()

    qtbot.waitUntil(lambda: len(manager.images) == 3 and not manager.busy, timeout=15000)
    result = manager.service.workspace.active_document
    assert result is not None
    assert result.name == "source.png - progowanie adaptacyjne - Gauss, 3x3, C=0, odwrócone"
    expected = [[255, 0, 255], [0, 255, 0], [255, 0, 255]]
    np.testing.assert_array_equal(result.pixels, expected)
    np.testing.assert_array_equal(source.pixels, pixels)

    output = tmp_path / "adaptive.png"
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *_: (str(output), "PNG (*.png)"))
    manager.save_as(result.document_id)
    np.testing.assert_array_equal(OpenCvImageReader().read(output), expected)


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
    menu = next(
        action.menu() for action in image.menuBar().actions() if action.text() == "Segmentacja"
    )
    assert isinstance(menu, QMenu)
    next(action for action in menu.actions() if action.text() == "Morfologia…").trigger()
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


def test_lab3_only_grabcut_is_enabled_for_rgb(tmp_path: Path, launcher: MainWindow) -> None:
    path = tmp_path / "rgb.png"
    QtImageWriter().write(np.full((3, 3, 3), [255, 0, 0], dtype=np.uint8), path)
    main = launcher
    doc = main.manager.open_path(path)
    menu = next(
        a.menu()
        for a in main.manager.images[doc.document_id].menuBar().actions()
        if a.text() == "Segmentacja"
    )
    assert isinstance(menu, QMenu)
    assert [action.text() for action in menu.actions() if action.isEnabled()] == [
        "Segmentacja GrabCut…"
    ]
    main.manager.close_all()


def test_lab3_grabcut_draws_rectangle_refines_mask_and_saves_png(
    qtbot: QtBot, tmp_path: Path, launcher: MainWindow, monkeypatch: pytest.MonkeyPatch
) -> None:
    manager = launcher.manager
    source_path, peer_path = tmp_path / "rgb.png", tmp_path / "other.png"
    source_pixels = np.full((32, 40, 3), (0, 129, 0), dtype=np.uint8)
    source_pixels[9:23, 12:28] = (255, 0, 0)
    writer = QtImageWriter()
    writer.write(source_pixels, source_path)
    writer.write(np.zeros((32, 40), dtype=np.uint8), peer_path)
    source = manager.open_path(source_path)
    peer = manager.open_path(peer_path)
    image = manager.images[source.document_id]
    menu = next(
        action.menu() for action in image.menuBar().actions() if action.text() == "Segmentacja"
    )
    assert isinstance(menu, QMenu)
    next(action for action in menu.actions() if action.text() == "Segmentacja GrabCut…").trigger()
    dialog = manager.tools[(source.document_id, "grabcut")]
    assert isinstance(dialog, GrabCutWindow)
    assert dialog.isVisible() and not dialog.isModal() and not dialog.apply.isEnabled()
    assert not dialog.foreground_button.isEnabled() and dialog.iterations.value() == 5

    canvas = dialog.canvas
    canvas.set_scale(300)
    viewport = canvas.viewport()
    first = canvas.mapFromScene(QPointF(32.5, 26.5))
    last = canvas.mapFromScene(QPointF(7.5, 5.5))
    qtbot.mousePress(viewport, Qt.MouseButton.LeftButton, pos=first)
    qtbot.mouseMove(viewport, last)
    qtbot.mouseRelease(viewport, Qt.MouseButton.LeftButton, pos=last)
    assert canvas.rectangle == (7, 5, 26, 22) and dialog.apply.isEnabled()

    manager.activate_context(peer.document_id)
    dialog.apply.click()
    qtbot.waitUntil(lambda: len(manager.images) == 3 and not manager.busy, timeout=15000)
    first_result = manager.service.workspace.active_document
    assert first_result is not None and first_result.name == "rgb.png - GrabCut - prostokąt"
    expected = np.zeros((32, 40), dtype=np.uint8)
    expected[9:23, 12:28] = 255
    np.testing.assert_array_equal(first_result.pixels, expected)
    assert dialog.background_button.isEnabled()
    assert dialog.foreground_button.isChecked()

    dialog.background_button.click()
    correction = canvas.mapFromScene(QPointF(19.5, 15.5))
    qtbot.mouseClick(viewport, Qt.MouseButton.LeftButton, pos=correction)
    dialog.foreground_button.click()
    correction = canvas.mapFromScene(QPointF(24.5, 18.5))
    qtbot.mouseClick(viewport, Qt.MouseButton.LeftButton, pos=correction)
    dialog.apply.click()
    qtbot.waitUntil(lambda: len(manager.images) == 4 and not manager.busy, timeout=15000)
    corrected = manager.service.workspace.active_document
    assert corrected is not None and corrected.document_id != first_result.document_id
    assert corrected.name == "rgb.png - GrabCut - poprawki"
    assert corrected.pixels[15, 19] == 0 and corrected.pixels[18, 24] == 255
    np.testing.assert_array_equal(first_result.pixels, expected)
    np.testing.assert_array_equal(source.pixels, source_pixels)

    output = tmp_path / "grabcut.png"
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *_: (str(output), "PNG (*.png)"))
    manager.save_as(corrected.document_id)
    np.testing.assert_array_equal(OpenCvImageReader().read(output), corrected.pixels)

    dialog.apply.click()
    assert manager.busy
    manager.close_image(source.document_id)
    qtbot.waitUntil(lambda: not manager.busy, timeout=15000)
    assert (source.document_id, "grabcut") not in manager.tools
    assert len(manager.images) == 3


def test_lab3_skeletonization_validates_source_and_saves_mask(
    qtbot: QtBot, tmp_path: Path, launcher: MainWindow, monkeypatch: pytest.MonkeyPatch
) -> None:
    manager = launcher.manager
    source_path, gray_path = tmp_path / "binary.png", tmp_path / "gray.png"
    pixels = np.full((4, 4), 255, dtype=np.uint8)
    writer = QtImageWriter()
    writer.write(pixels, source_path)
    writer.write(np.full_like(pixels, 100), gray_path)
    source = manager.open_path(source_path)
    gray = manager.open_path(gray_path)

    warnings: list[str] = []
    monkeypatch.setattr(QMessageBox, "warning", lambda _owner, _title, text: warnings.append(text))
    for document_id in (gray.document_id, source.document_id):
        image = manager.images[document_id]
        menu = next(
            action.menu() for action in image.menuBar().actions() if action.text() == "Segmentacja"
        )
        assert isinstance(menu, QMenu)
        next(action for action in menu.actions() if action.text() == "Szkieletyzacja").trigger()
        qtbot.waitUntil(lambda: not manager.busy, timeout=15000)

    assert len(warnings) == 1 and "Najpierw wykonaj progowanie" in warnings[0]
    assert len(manager.images) == 3 and not manager.tools
    result = manager.service.workspace.active_document
    assert result is not None and result.name == "binary.png - szkieletyzacja"
    expected = np.zeros_like(pixels)
    expected[1, 1] = 255
    np.testing.assert_array_equal(result.pixels, expected)
    np.testing.assert_array_equal(source.pixels, pixels)

    output = tmp_path / "skeleton.png"
    monkeypatch.setattr(QFileDialog, "getSaveFileName", lambda *_: (str(output), "PNG (*.png)"))
    manager.save_as(result.document_id)
    np.testing.assert_array_equal(OpenCvImageReader().read(output), expected)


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
