"""Integracyjne testy systemowych okien, narzędzi i workflow LAB1 (Windows/offscreen)."""

import hashlib
from pathlib import Path
from uuid import UUID

import numpy as np
import pytest
from PySide6.QtCore import QSettings, Qt
from PySide6.QtWidgets import QMenu, QMenuBar, QMessageBox
from pytestqt.qtbot import QtBot

from apo.application.open_image import OpenImage
from apo.application.workspace_service import WorkspaceService
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter
from apo.ui.channel_histogram_window import ChannelHistogramWindow
from apo.ui.histogram_window import HistogramWindow
from apo.ui.lab2_window import Lab2Window
from apo.ui.lut_dialog import LutDialog
from apo.ui.main_window import MainWindow
from apo.ui.operations_window import OperationsWindow


def launcher(qtbot: QtBot, *, settings: QSettings | None = None) -> MainWindow:
    main = MainWindow(
        WorkspaceService(OpenImage(OpenCvImageReader()), QtImageWriter()), settings=settings
    )
    qtbot.addWidget(main)
    main.show()
    return main


def _submenu(parent: QMenuBar | QMenu, title: str) -> QMenu:
    menu = next(action.menu() for action in parent.actions() if action.text() == title)
    assert isinstance(menu, QMenu)
    return menu


def _menu_layout(bar: QMenuBar) -> QMenu:
    return _submenu(_submenu(bar, "Widok"), "Układ menu")


def _trigger_lab2_action(main: MainWindow, document_id: UUID, title: str) -> Lab2Window:
    image = main.manager.images[document_id]
    menu = _submenu(image.menuBar(), "Arytmetyka i filtry")
    next(action for action in menu.actions() if action.text() == title).trigger()
    dialog = main.manager.tools[(document_id, "lab2")]
    assert isinstance(dialog, Lab2Window)
    return dialog


def test_lab2_menu_routes_all_operations_to_the_source_document(
    qtbot: QtBot, tmp_path: Path
) -> None:
    main = launcher(qtbot)
    manager = main.manager
    path = tmp_path / "gray.png"
    QtImageWriter().write(np.zeros((8, 8), dtype=np.uint8), path)
    source, peer = manager.open_path(path), manager.open_path(path)
    try:
        bar = manager.images[source.document_id].menuBar()
        _menu_layout(bar).actions()[1].trigger()
        menu = _submenu(bar, "LAB 2")
        logic = _submenu(menu, "Logika i maski")
        operations = []
        for action in (*menu.actions(), *logic.actions()):
            if not action.isVisible() or action.isSeparator() or action.menu() is not None:
                continue
            manager.activate_context(peer.document_id)
            action.trigger()
            dialog = manager.tools[(source.document_id, "lab2")]
            assert isinstance(dialog, Lab2Window) and dialog.document_id == source.document_id
            assert (peer.document_id, "lab2") not in manager.tools
            operations.append(dialog.operation.currentData())
        assert sorted(operations) == sorted(key for _, key in Lab2Window.OPERATIONS)
    finally:
        manager.close_all()


def test_lab2_runs_selected_kirsch_direction_on_source(qtbot: QtBot, tmp_path: Path) -> None:
    main = launcher(qtbot)
    source_path = tmp_path / "kirsch.png"
    pixels = np.zeros((3, 3), dtype=np.uint8)
    pixels[0, 1] = 10
    QtImageWriter().write(pixels, source_path)
    manager = main.manager
    source = manager.open_path(source_path)
    try:
        dialog = _trigger_lab2_action(main, source.document_id, "Kirsch - detekcja kierunkowa…")
        assert dialog.operation.currentData() == "kirsch"
        dialog.kernel.setCurrentIndex(dialog.kernel.findData("kirsch_n"))
        dialog.apply.click()

        qtbot.waitUntil(lambda: len(manager.images) == 2 and not manager.busy, timeout=15000)
        result = manager.service.workspace.active_document
        assert result is not None and result.name == "kirsch.png - Kirsch - kierunek N"
        assert result.pixels[1, 1] == 50
        np.testing.assert_array_equal(source.pixels, pixels)
    finally:
        manager.close_all()


@pytest.mark.parametrize(
    ("title", "operation", "variant", "expected"),
    [
        ("Wygładzanie…", "smooth", "weighted", 53),
        ("Wyostrzanie…", "sharpen", "laplace_gauss", 165),
        ("Sobel - detekcja krawędzi…", "sobel", "sobel_y", 120),
    ],
)
def test_lab2_filter_runs_from_its_menu_action(
    qtbot: QtBot, tmp_path: Path, title: str, operation: str, variant: str, expected: int
) -> None:
    main = launcher(qtbot)
    manager = main.manager
    pixels = np.zeros((11, 11), dtype=np.uint8)
    if operation == "smooth":
        pixels[5, 5] = 160
    elif operation == "sharpen":
        pixels.fill(80)
        pixels[5, 5] = 85
    else:
        pixels[5:] = 30
    path = tmp_path / "source.png"
    QtImageWriter().write(pixels, path)
    source = manager.open_path(path)
    try:
        dialog = _trigger_lab2_action(main, source.document_id, title)
        assert dialog.operation.currentData() == operation
        dialog.kernel.setCurrentIndex(dialog.kernel.findData(variant))
        if operation == "smooth":
            dialog.center_weight.setValue(4)
        dialog.apply.click()
        qtbot.waitUntil(lambda: len(manager.images) == 2 and not manager.busy, timeout=15000)
        result = manager.service.workspace.active_document
        assert result is not None and result.pixels[5, 5] == expected
        np.testing.assert_array_equal(source.pixels, pixels)
    finally:
        manager.close_all()


def test_lab2_lena_multiply_and_signed_difference_from_menu(qtbot: QtBot) -> None:
    main = launcher(qtbot)
    manager = main.manager
    workspace = manager.service.workspace
    lena = Path(__file__).resolve().parents[2] / "resources" / "bmp_bw_lena.bmp"
    source = manager.open_path(lena)
    try:
        dialog = _trigger_lab2_action(main, source.document_id, "Mnożenie przez liczbę…")
        assert dialog.operation.currentData() == "mul_const"
        dialog.constant.setValue(4)
        dialog.apply.click()
        qtbot.waitUntil(lambda: len(manager.images) == 2 and not manager.busy, timeout=15000)
        multiplied = workspace.active_document
        assert multiplied is not None
        assert dialog.peer.findData(multiplied.document_id) >= 0
        expected_b = np.clip(source.pixels.astype(np.int16) * 4, 0, 255)
        np.testing.assert_array_equal(multiplied.pixels, expected_b)

        assert _trigger_lab2_action(main, source.document_id, "Różnica A - B…") is dialog
        assert dialog.peer.currentData() == multiplied.document_id
        dialog.apply.click()
        qtbot.waitUntil(lambda: len(manager.images) == 3 and not manager.busy, timeout=15000)
        difference = workspace.active_document
        assert difference is not None and difference.name.endswith("A - B (0 = 128)")
        expected = (source.pixels.astype(np.int16) - expected_b + 256) // 2
        np.testing.assert_array_equal(difference.pixels, expected)
        assert 0 < difference.pixels.min() < difference.pixels.max() < 128

        dialog.difference_order.setCurrentIndex(dialog.difference_order.findData(True))
        dialog.difference_view.setCurrentIndex(dialog.difference_view.findData(False))
        dialog.apply.click()
        qtbot.waitUntil(lambda: len(manager.images) == 4 and not manager.busy, timeout=15000)
        reverse = workspace.active_document
        assert reverse is not None and reverse.name.endswith("B - A")
        np.testing.assert_array_equal(reverse.pixels, expected_b - source.pixels)
    finally:
        manager.close_all()


def test_histogram_is_modeless_and_pinned_to_selected_document(
    qtbot: QtBot, tmp_path: Path
) -> None:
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
    assert isinstance(histogram_a, HistogramWindow)
    assert histogram_a.isVisible()
    assert histogram_a.channel.count() == 1  # Nie zmieniamy progowania monochromatycznego.
    for index, channel in enumerate("RGB"):
        histogram_b = main.manager.tools[(b.document_id, f"histogram_{channel}")]
        assert isinstance(histogram_b, ChannelHistogramWindow)
        assert histogram_b.isVisible()
        assert histogram_b.channel_index == index
        assert histogram_b.document_id == b.document_id
    assert (b.document_id, "histogram") not in main.manager.tools
    assert len(main.manager.tools) == 4
    main.manager.show_histogram(b.document_id)
    assert len(main.manager.tools) == 4  # Ponowne wywołanie aktywuje te same okna.
    main.manager.close_image(a.document_id)
    qtbot.waitUntil(lambda: (a.document_id, "histogram") not in main.manager.tools)
    assert b.document_id in main.manager.images
    assert main.manager.tools[(b.document_id, "histogram_R")].isVisible()
    main.manager.close_all()


def test_rgba_opens_four_independent_histograms_and_reopens_closed_channel(
    qtbot: QtBot, tmp_path: Path
) -> None:
    path = tmp_path / "rgba.png"
    pixels = np.array([[[10, 20, 30, 0], [200, 100, 50, 255]]], dtype=np.uint8)
    QtImageWriter().write(pixels, path)
    main = launcher(qtbot)
    document = main.manager.open_path(path)
    assert document.pixels.shape == (1, 2, 4)
    menu_bar = main.manager.images[document.document_id].menuBar()
    _menu_layout(menu_bar).actions()[1].trigger()
    lab1 = _submenu(menu_bar, "LAB 1")
    analysis = _submenu(lab1, "Analiza")
    enabled_actions = [
        action.text()
        for action in lab1.actions()
        if action.isVisible() and not action.isSeparator() and action.isEnabled()
    ]
    assert enabled_actions == ["Analiza"]
    assert not _submenu(menu_bar, "LAB 2").isEnabled()
    next(
        action for action in analysis.actions() if action.text() == "Histogramy kanałów…"
    ).trigger()
    windows = [main.manager.tools[(document.document_id, f"histogram_{c}")] for c in "RGBA"]
    assert len({id(window) for window in windows}) == 4
    assert all(
        isinstance(window, ChannelHistogramWindow) and window.isVisible() for window in windows
    )
    assert windows[3].plot._values[0] == 1  # Alfa: jeden całkiem przezroczysty piksel.
    assert windows[3].plot._values[255] == 1
    windows[3].close()
    qtbot.waitUntil(lambda: (document.document_id, "histogram_A") not in main.manager.tools)
    main.manager.show_histogram(document.document_id)
    assert len([key for key in main.manager.tools if key[0] == document.document_id]) == 4
    assert main.manager.tools[(document.document_id, "histogram_A")].isVisible()
    main.manager.close_image(document.document_id)
    qtbot.waitUntil(lambda: not any(key[0] == document.document_id for key in main.manager.tools))


def test_launcher_is_minimal_and_tools_are_in_image_menu(qtbot: QtBot, tmp_path: Path) -> None:
    main = launcher(qtbot)
    assert main.open_button.text() == "Otwórz obrazy…"
    assert not hasattr(main, "hist_button")
    assert not hasattr(main, "lut_button")
    assert not hasattr(main, "operations_button")
    assert main.link_zoom_action.isCheckable()
    assert main.menuBar().actions()[0].text() == "Plik"
    assert main.menuBar().actions()[1].text() == "Okna"
    path = tmp_path / "gray.png"
    QtImageWriter().write(np.array([[40]], dtype=np.uint8), path)
    document = main.manager.open_path(path)
    try:
        image = main.manager.images[document.document_id]
        analysis_menu = _submenu(image.menuBar(), "Analiza")
        histogram_action = next(
            action
            for action in analysis_menu.actions()
            if action.text() == "Histogram i progowanie…"
        )
        assert histogram_action.shortcut().toString() == "Ctrl+H"
        histogram_action.trigger()
        assert (document.document_id, "histogram") in main.manager.tools

        lut_action = next(
            action for action in analysis_menu.actions() if action.text() == "Tablica LUT…"
        )
        assert lut_action.shortcut().toString() == "Ctrl+L"
        lut_action.trigger()
        assert (document.document_id, "lut") in main.manager.tools

        transforms = _submenu(image.menuBar(), "Przekształcenia")
        next(
            action
            for action in transforms.actions()
            if action.text() == "Redukcja poziomów szarości…"
        ).trigger()
        operations = main.manager.tools[(document.document_id, "operations")]
        assert (
            isinstance(operations, OperationsWindow)
            and operations.operation.currentData() == "requantize"
        )
    finally:
        main.manager.close_all()


def test_menu_layout_switches_all_windows_and_remembers_selection(
    qtbot: QtBot, tmp_path: Path
) -> None:
    config = str(tmp_path / "settings.ini")
    settings = QSettings(config, QSettings.Format.IniFormat)
    main = launcher(qtbot, settings=settings)
    manager = main.manager
    gray = tmp_path / "gray.png"
    color = tmp_path / "color.png"
    QtImageWriter().write(np.zeros((8, 8), dtype=np.uint8), gray)
    colors = np.zeros((8, 8, 3), dtype=np.uint8)
    colors[:, :, 0] = 255
    QtImageWriter().write(colors, color)
    general_titles = [
        "Plik",
        "Obraz",
        "Analiza",
        "Przekształcenia",
        "Arytmetyka i filtry",
        "Segmentacja",
        "Analiza kształtu",
        "Widok",
    ]
    lab_titles = ["Plik", "Obraz", "LAB 1", "LAB 2", "LAB 3", "LAB 4", "Widok"]
    try:
        source = manager.open_path(gray)
        peer = manager.open_path(color)
        source_bar = manager.images[source.document_id].menuBar()
        peer_bar = manager.images[peer.document_id].menuBar()
        general, lab = _menu_layout(source_bar).actions()
        assert [general.text(), lab.text()] == ["Menu ogólne", "Menu LAB"]
        assert general.isChecked() and not lab.isChecked()
        assert [action.text() for action in source_bar.actions()] == general_titles
        assert not _submenu(peer_bar, "Przekształcenia").isEnabled()

        analysis = _submenu(source_bar, "Analiza")
        arithmetic = _submenu(source_bar, "Arytmetyka i filtry")
        assert [
            action.text()
            for action in arithmetic.actions()
            if action.isVisible() and not action.isSeparator()
        ] == [
            "Wszystkie operacje…",
            "Mnożenie przez liczbę…",
            "Różnica A - B…",
            "Różnica bezwzględna…",
            "Wygładzanie…",
            "Wyostrzanie…",
            "Kirsch - detekcja kierunkowa…",
            "Sobel - detekcja krawędzi…",
        ]
        next(
            action for action in arithmetic.actions() if action.text() == "Wszystkie operacje…"
        ).trigger()
        tool = manager.tools[(source.document_id, "lab2")]
        assert isinstance(tool, Lab2Window)

        lab.trigger()
        assert lab.isChecked() and not general.isChecked()
        for bar in (source_bar, peer_bar):
            assert [action.text() for action in bar.actions()] == lab_titles
            assert _menu_layout(bar).actions()[1].isChecked()
        assert _submenu(_submenu(source_bar, "LAB 1"), "Analiza") is analysis
        assert _submenu(source_bar, "LAB 2") is arithmetic
        _submenu(arithmetic, "Logika i maski").actions()[0].trigger()
        assert manager.tools[(source.document_id, "lab2")] is tool
        assert tool.operation.currentData() == "not"
        assert (peer.document_id, "lab2") not in manager.tools

        new_doc = manager.open_path(gray)
        new_bar = manager.images[new_doc.document_id].menuBar()
        assert [action.text() for action in new_bar.actions()] == lab_titles
        _menu_layout(peer_bar).actions()[0].trigger()
        for bar in (source_bar, peer_bar, new_bar):
            assert [action.text() for action in bar.actions()] == general_titles
            assert _menu_layout(bar).actions()[0].isChecked()
        assert _submenu(source_bar, "Analiza") is analysis
        assert manager.tools[(source.document_id, "lab2")] is tool
        lab.trigger()
    finally:
        manager.close_all()
        main.close()

    settings.sync()
    reopened = launcher(qtbot, settings=QSettings(config, QSettings.Format.IniFormat))
    try:
        document = reopened.manager.open_path(gray)
        bar = reopened.manager.images[document.document_id].menuBar()
        assert [action.text() for action in bar.actions()] == lab_titles
        assert _menu_layout(bar).actions()[1].isChecked()
    finally:
        reopened.manager.close_all()


def test_threshold_result_opens_new_native_window(qtbot: QtBot, tmp_path: Path) -> None:
    path = tmp_path / "threshold.png"
    QtImageWriter().write(np.array([[127, 128, 129]], dtype=np.uint8), path)
    main = launcher(qtbot)
    source = main.manager.open_path(path)
    menu_bar = main.manager.images[source.document_id].menuBar()
    analysis = _submenu(menu_bar, "Analiza")
    next(
        action for action in analysis.actions() if action.text() == "Histogram i progowanie…"
    ).trigger()
    histogram = main.manager.tools[(source.document_id, "histogram")]
    assert isinstance(histogram, HistogramWindow)
    histogram.threshold_spin.setValue(128)
    histogram.binary_button.click()
    qtbot.waitUntil(lambda: len(main.manager.images) == 2, timeout=15000)
    other = next(
        d for d in main._service.workspace.documents if d.document_id != source.document_id
    )
    np.testing.assert_array_equal(other.pixels, [[0, 0, 255]])
    histogram.inverse_button.click()
    qtbot.waitUntil(lambda: len(main.manager.images) == 3, timeout=15000)
    inverse = next(
        d
        for d in main._service.workspace.documents
        if d.document_id not in {source.document_id, other.document_id}
    )
    np.testing.assert_array_equal(inverse.pixels, [[127, 128, 0]])
    np.testing.assert_array_equal(source.pixels, [[127, 128, 129]])
    main.manager.close_all()


def test_about_dialog_kept_identical_after_gui_migration(qtbot: QtBot, monkeypatch) -> None:
    main = launcher(qtbot)
    observed = []
    monkeypatch.setattr(
        QMessageBox, "about", lambda parent, title, text: observed.append((title, text))
    )
    main._show_about()
    assert len(observed) == 1
    assert observed[0][0] == "O programie"
    assert hashlib.sha256(observed[0][1].encode("utf-8")).hexdigest() == (
        "ad9a82b46430cc762761ae6f2f48929494879ce71e7e5e227fbd718d330acb0a"
    )


def test_lut_is_independent_window_and_count_changes_do_not_modify_pixels(
    qtbot: QtBot, tmp_path: Path
) -> None:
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
    main.link_zoom_action.setChecked(True)
    main.manager.images[ids[0]].view.set_scale(73)
    assert round(main.manager.images[ids[1]].view.percent) == 73
    main.manager.arrange("tile")
    assert all(w.isVisible() for w in main.manager.images.values())
    main.manager.close_all()


def test_arrange_keeps_native_frames_inside_screen_and_restores_maximized_state(
    qtbot: QtBot, tmp_path: Path
) -> None:
    path = tmp_path / "layout.png"
    QtImageWriter().write(np.zeros((40, 60), dtype=np.uint8), path)
    main = launcher(qtbot)
    manager = main.manager
    source = manager.open_path(path)
    window = manager.images[source.document_id]
    try:
        area = main.screen().availableGeometry()
        manager.arrange("tile")
        qtbot.waitUntil(lambda: area.contains(window.frameGeometry()))
        assert not window.isMaximized() and not window.isFullScreen()

        window.showMaximized()
        qtbot.waitUntil(window.isMaximized)
        view_menu = next(
            action.menu() for action in window.menuBar().actions() if action.text() == "Widok"
        )
        assert isinstance(view_menu, QMenu)
        next(action for action in view_menu.actions() if action.text() == "Pełny ekran").trigger()
        qtbot.waitUntil(window.isFullScreen)
        qtbot.keyClick(window, Qt.Key.Key_Escape)
        qtbot.waitUntil(lambda: window.isMaximized() and not window.isFullScreen())

        manager.duplicate(source.document_id)
        manager.arrange("tile")
        first, second = manager.images.values()
        qtbot.waitUntil(
            lambda: area.contains(first.frameGeometry()) and area.contains(second.frameGeometry())
        )
        assert not first.frameGeometry().intersects(second.frameGeometry())
        if area.width() >= 1200:
            for _ in range(3):
                manager.duplicate(source.document_id)
            manager.arrange("tile")
            frames = [other.frameGeometry() for other in manager.images.values()]
            assert all(area.contains(frame) for frame in frames)
            assert all(
                not frame.intersects(other)
                for index, frame in enumerate(frames)
                for other in frames[index + 1 :]
            )
        manager.arrange("cascade")
        qtbot.waitUntil(
            lambda: all(area.contains(w.frameGeometry()) for w in manager.images.values())
        )
    finally:
        manager.close_all()
