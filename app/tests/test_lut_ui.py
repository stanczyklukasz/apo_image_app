"""Niemodalna, edytowalna LUT histogramu i osobna LUT p→q."""

import numpy as np
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel
from pytestqt.qtbot import QtBot

from apo.algorithms.histogram import count_histogram
from apo.domain.image_document import ImageDocument
from apo.ui.lut_dialog import LutDialog


def test_lut_256_levels_edit_working_copy_and_restore(qtbot: QtBot) -> None:
    pixels = np.array([[0, 0, 128, 255]], dtype=np.uint8)
    counts = count_histogram(pixels)
    dialog = LutDialog(ImageDocument(pixels=pixels, title="test"), counts)
    qtbot.addWidget(dialog)
    dialog.show()
    model = dialog._model
    assert model.rowCount() == 256
    assert model.columnCount() == 2
    idx = model.index(0, 1)
    assert model.data(idx) == "2"
    assert model.flags(idx) & Qt.ItemFlag.ItemIsEditable
    assert model.setData(idx, "30")
    assert model.modified
    assert model.data(idx) == "30"
    np.testing.assert_array_equal(count_histogram(pixels), counts)
    assert not model.setData(idx, "-1")
    model.restore()
    assert model.data(idx) == "2"
    assert not model.modified
    dialog.level.setValue(255)
    assert dialog.table.currentIndex().row() == 255
    dialog.close()


def test_lut_mapping_and_rgba_description(qtbot: QtBot) -> None:
    pixel = np.array([[[10, 20, 30, 0]]], dtype=np.uint8)
    dialog = LutDialog(ImageDocument(pixels=pixel, title="alfa"), count_histogram(pixel))
    qtbot.addWidget(dialog)
    assert dialog._model.columnCount() == 4
    labels = [label.text() for label in dialog.findChildren(QLabel)]
    assert "Zliczane są wszystkie piksele RGB; kanał alfa jest pomijany." in labels
    model = dialog.mapping_model
    assert model.setData(model.index(0, 1), "255")
    assert model.mapping()[0] == 255
    assert not model.setData(model.index(0, 1), "256")
    dialog.close()
