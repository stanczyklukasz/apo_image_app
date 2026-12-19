"""Testy narzędzi LAB4 związanych z dokumentem źródłowym."""

import csv
from pathlib import Path

import numpy as np
from PySide6.QtWidgets import QFileDialog, QGraphicsPixmapItem, QMenu, QTableWidget
from pytest import MonkeyPatch
from pytestqt.qtbot import QtBot

from apo.application.open_image import OpenImage
from apo.application.workspace_service import WorkspaceService
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter
from apo.infrastructure.object_report_csv import write_object_report
from apo.ui.hough_window import HoughWindow
from apo.ui.main_window import MainWindow
from apo.ui.object_features_window import ObjectFeaturesWindow


def _cell(table: QTableWidget, row: int, column: int) -> str:
    item = table.item(row, column)
    assert item is not None
    return item.text()


def test_lab4_selects_and_highlights_object_from_the_source_document(
    qtbot: QtBot, tmp_path: Path, monkeypatch: MonkeyPatch
) -> None:
    writer = QtImageWriter()
    main = MainWindow(
        WorkspaceService(
            OpenImage(OpenCvImageReader()), writer, object_report_writer=write_object_report
        )
    )
    qtbot.addWidget(main)
    main.show()
    manager = main.manager
    pixels = np.zeros((8, 10), dtype=np.uint8)
    pixels[1:3, 1:3] = 255
    pixels[5:7, 7:9] = 255
    source_path, gray_path = tmp_path / "objects.png", tmp_path / "gray.png"
    writer.write(pixels, source_path)
    writer.write(np.full_like(pixels, 127), gray_path)
    source, peer = manager.open_path(source_path), manager.open_path(gray_path)
    image = manager.images[source.document_id]

    try:
        menu = next(
            action.menu()
            for action in image.menuBar().actions()
            if action.text() == "Analiza kształtu"
        )
        assert isinstance(menu, QMenu)
        next(action for action in menu.actions() if action.text() == "Cechy obiektu…").trigger()
        tool = manager.tools[(source.document_id, "object_features")]
        assert isinstance(tool, ObjectFeaturesWindow) and not tool.isModal()
        qtbot.waitUntil(tool.export.isEnabled, timeout=15000)
        assert tool.table.rowCount() == 30
        assert _cell(tool.table, 0, 1) == "8"
        assert _cell(tool.table, 1, 1) == "16"
        assert _cell(tool.table, 6, 0) == "m00"
        assert tool.selection.currentText() == "Cała maska" and tool.selection.count() == 3
        overlay = image.view.scene().items()[0]
        assert isinstance(overlay, QGraphicsPixmapItem) and overlay.zValue() > 0
        rendered = overlay.pixmap().toImage()
        assert rendered.pixelColor(1, 1).alpha() == rendered.pixelColor(7, 5).alpha() == 160
        assert rendered.pixelColor(0, 0).alpha() == 0

        manager.activate_context(peer.document_id)
        image.view.set_scale(200)
        tool.selection.setCurrentIndex(1)
        rendered = overlay.pixmap().toImage()
        assert sorted([rendered.pixelColor(1, 1).alpha(), rendered.pixelColor(7, 5).alpha()]) == [
            0,
            160,
        ]
        assert not tool.export.isEnabled()
        qtbot.waitUntil(tool.export.isEnabled, timeout=15000)
        assert _cell(tool.table, 0, 1) == "4"
        assert len(manager.images[peer.document_id].view.scene().items()) == 1

        report_path = tmp_path / "cechy.csv"

        def accept_save(dialog: QFileDialog) -> int:
            assert dialog.defaultSuffix() == "csv"
            dialog.setOption(QFileDialog.Option.DontUseNativeDialog)
            dialog.selectFile(str(report_path.with_suffix("")))
            return 1

        monkeypatch.setattr(QFileDialog, "exec", accept_save)
        tool.export.click()
        assert report_path.read_bytes().startswith(b"\xef\xbb\xbf")
        with report_path.open(encoding="utf-8-sig", newline="") as file:
            reports = list(csv.DictReader(file, delimiter=";"))
        (row,) = reports
        assert len(row) == 33
        assert row["obraz"] == source.name and row["obiekt"] == "Obiekt 1"
        assert row["polaryzacja"] == "Jasny na ciemnym tle"
        assert row["pole_px2"] == "4" and row["obwod_px"] == "8" and row["m00"] == "4,0"
        assert float(row["equivalentDiameter_px"].replace(",", ".")) > 2

        tool.polarity.setCurrentIndex(1)
        qtbot.waitUntil(tool.export.isEnabled, timeout=15000)
        assert _cell(tool.table, 0, 1) == "72"
        assert tool.selection.count() == 1 and tool.selection.currentText() == "Obiekt 1"
        highlight = image.view.scene().items()[0]
        assert isinstance(highlight, QGraphicsPixmapItem)
        assert highlight.pixmap().toImage().pixelColor(0, 0).alpha() == 160
        assert highlight.pixmap().toImage().pixelColor(1, 1).alpha() == 0
        np.testing.assert_array_equal(source.pixels, pixels)

        tool.close()
        qtbot.waitUntil(lambda: (source.document_id, "object_features") not in manager.tools)
        assert len(image.view.scene().items()) == 1

        manager.show_object_features(peer.document_id)
        invalid = manager.tools[(peer.document_id, "object_features")]
        assert isinstance(invalid, ObjectFeaturesWindow)
        qtbot.waitUntil(lambda: "Najpierw wykonaj segmentację" in invalid.status.text())
        assert not invalid.selection.isEnabled() and not invalid.export.isEnabled()
        assert len(manager.images) == 2
        manager.close_image(peer.document_id)
        qtbot.waitUntil(lambda: (peer.document_id, "object_features") not in manager.tools)

        manager.show_object_features(source.document_id)
        assert manager.busy
        manager.close_image(source.document_id)
        qtbot.waitUntil(lambda: not manager.busy and not manager.tools, timeout=15000)
        assert not manager.images
    finally:
        qtbot.waitUntil(lambda: not manager.busy, timeout=15000)
        manager.close_all()


def test_lab4_hough_from_menu_creates_result_for_the_source(qtbot: QtBot, tmp_path: Path) -> None:
    writer = QtImageWriter()
    workspace = WorkspaceService(OpenImage(OpenCvImageReader()), writer)
    main = MainWindow(workspace)
    qtbot.addWidget(main)
    main.show()
    manager = main.manager
    sample_path = Path(__file__).resolve().parents[2] / "resources" / "lab4" / "hough_proste.png"
    peer_path = tmp_path / "empty.png"
    writer.write(np.zeros((96, 96), dtype=np.uint8), peer_path)
    source = manager.open_path(sample_path)
    source_pixels = source.pixels.copy()
    peer = manager.open_path(peer_path)
    image = manager.images[source.document_id]

    try:
        menu = next(
            action.menu()
            for action in image.menuBar().actions()
            if action.text() == "Analiza kształtu"
        )
        assert isinstance(menu, QMenu)
        next(
            action for action in menu.actions() if action.text() == "Detekcja prostych (Hough)…"
        ).trigger()
        tool = manager.tools[(source.document_id, "hough")]
        assert isinstance(tool, HoughWindow) and not tool.isModal()
        default_votes = tool.min_votes.value()
        manager.activate_context(peer.document_id)

        tool.min_votes.setValue(tool.min_votes.maximum())
        tool.apply.click()
        assert not tool.apply.isEnabled()
        qtbot.waitUntil(tool.apply.isEnabled, timeout=15000)
        assert "Brak wykrytych prostych" in tool.status.text()
        assert len(manager.images) == 2

        tool.min_votes.setValue(default_votes)
        tool.apply.click()
        qtbot.waitUntil(tool.apply.isEnabled, timeout=15000)
        assert tool.status.text().startswith("Liczba wykrytych prostych:")
        (result_id,) = manager.images.keys() - {source.document_id, peer.document_id}
        result = workspace.workspace.get(result_id)
        assert result.name.startswith(source.name) and result.pixels.shape == source.pixels.shape
        assert 96 in result.pixels and 255 in result.pixels
        output_path = tmp_path / "hough.png"
        workspace.save(result_id, output_path)
        np.testing.assert_array_equal(manager.open_path(output_path).pixels, result.pixels)
        np.testing.assert_array_equal(source.pixels, source_pixels)
    finally:
        qtbot.waitUntil(lambda: not manager.busy, timeout=15000)
        manager.close_all()
