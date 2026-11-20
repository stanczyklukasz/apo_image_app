"""Integracyjne testy systemowych okien, narzędzi i workflow LAB1 (Windows/offscreen)."""

import hashlib
from pathlib import Path

import numpy as np
from PySide6.QtWidgets import QMessageBox
from pytestqt.qtbot import QtBot

from apo.application.open_image import OpenImage
from apo.application.workspace_service import WorkspaceService
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter
from apo.ui.histogram_window import HistogramWindow
from apo.ui.lut_dialog import LutDialog
from apo.ui.main_window import MainWindow


def launcher(qtbot: QtBot) -> MainWindow:
    main = MainWindow(WorkspaceService(OpenImage(OpenCvImageReader()), QtImageWriter()))
    qtbot.addWidget(main)
    main.show()
    return main


def test_histogram_is_modeless_and_pinned_to_selected_document(qtbot: QtBot, tmp_path: Path) -> None:
    first = tmp_path / "a.png"
    second = tmp_path / "b.png"
    QtImageWriter().write(np.array([[0, 127, 255]], dtype=np.uint8), first)
    QtImageWriter().write(np.array([[[255, 0, 0], [0, 255, 0]]], dtype=np.uint8), second)
    main = launcher(qtbot)
    a = main.manager.open_path(first)
    b = main.manager.open_path(second)
    main.manager.show_histogram(a.document_id)
    main.manager.show_histogram(b.document_id)
    histogram_a = main.manager.tools[(a.document_id, "histogram")]
    histogram_b = main.manager.tools[(b.document_id, "histogram")]
    assert isinstance(histogram_a, HistogramWindow)
    assert isinstance(histogram_b, HistogramWindow)
    assert histogram_a.isVisible() and histogram_b.isVisible()
    assert histogram_a.channel.count() == 1
    assert histogram_b.channel.count() == 3
    main.manager.close_image(a.document_id)
    qtbot.waitUntil(lambda: (a.document_id, "histogram") not in main.manager.tools)
    assert b.document_id in main.manager.images
    assert histogram_b.isVisible()
    main.manager.close_all()


def test_threshold_result_opens_new_native_window(qtbot: QtBot, tmp_path: Path) -> None:
    path = tmp_path / "threshold.png"
    QtImageWriter().write(np.array([[127, 128, 129]], dtype=np.uint8), path)
    main = launcher(qtbot)
    source = main.manager.open_path(path)
    main.manager.show_histogram(source.document_id)
    histogram = main.manager.tools[(source.document_id, "histogram")]
    histogram.threshold_spin.setValue(128)
    histogram.binary_button.click()
    qtbot.waitUntil(lambda: len(main.manager.images) == 2, timeout=15000)
    other = next(d for d in main._service.workspace.documents if d.document_id != source.document_id)
    np.testing.assert_array_equal(other.pixels, [[0, 0, 255]])
    np.testing.assert_array_equal(source.pixels, [[127, 128, 129]])
    main.manager.close_all()


def test_about_dialog_kept_identical_after_gui_migration(qtbot: QtBot, monkeypatch) -> None:
    main = launcher(qtbot)
    observed = []
    monkeypatch.setattr(QMessageBox, "about", lambda parent, title, text: observed.append((title, text)))
    main._show_about()
    assert len(observed) == 1
    assert observed[0][0] == "O programie"
    assert hashlib.sha256(observed[0][1].encode("utf-8")).hexdigest() == (
        "ad9a82b46430cc762761ae6f2f48929494879ce71e7e5e227fbd718d330acb0a"
    )


def test_lut_is_independent_window_and_count_changes_do_not_modify_pixels(qtbot: QtBot, tmp_path: Path) -> None:
    path = tmp_path / "test.png"
    pixels = np.array([[0, 0, 255]], dtype=np.uint8)
    QtImageWriter().write(pixels, path)
    main = launcher(qtbot)
    doc = main.manager.open_path(path)
    main.manager.show_lut(doc.document_id)
    dialog = main.manager.tools[(doc.document_id, "lut")]
    assert isinstance(dialog, LutDialog)
    assert dialog.isWindow() and dialog.isVisible()
    assert dialog._model.setData(dialog._model.index(0, 1), "999")
    np.testing.assert_array_equal(doc.pixels, pixels)
    dialog.close()
    qtbot.waitUntil(lambda: (doc.document_id, "lut") not in main.manager.tools)
    assert doc.document_id in main.manager.images
    main.manager.close_all()


def test_window_link_zoom_and_arrange(qtbot: QtBot, tmp_path: Path) -> None:
    image = np.full((100, 120), 80, dtype=np.uint8)
    path = tmp_path / "link.png"
    QtImageWriter().write(image, path)
    main = launcher(qtbot)
    a = main.manager.open_path(path)
    main.manager.duplicate(a.document_id)
    assert len(main.manager.images) == 2
    ids = list(main.manager.images)
    main.link_zoom.setChecked(True)
    main.manager.images[ids[0]].view.set_scale(73)
    assert round(main.manager.images[ids[1]].view.percent) == 73
    main.manager.arrange("tile")
    assert all(w.isVisible() for w in main.manager.images.values())
    main.manager.close_all()
