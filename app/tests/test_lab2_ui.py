"""LAB 2: test okna parametrów (wymaga PySide6, pytest-qt oraz Windows smoke)."""

import numpy as np

from apo.domain.image_document import ImageDocument
from apo.ui.lab2_window import Lab2Window


def test_lab2_dialog_exposes_all_five_tasks(qtbot):
    doc = ImageDocument(pixels=np.zeros((20, 20), dtype=np.uint8), title="A")
    other = ImageDocument(pixels=np.ones((20, 20), dtype=np.uint8), title="B")
    dlg = Lab2Window(doc, [doc, other])
    qtbot.addWidget(dlg)
    assert dlg.operation.count() == 15
    assert dlg.peer.count() == 1
    assert dlg.kernel.count() == 16
    assert dlg.border.count() == 3
    assert dlg.median_size.count() == 4
    dlg.operation.setCurrentIndex(dlg.operation.findData("add_images"))
    assert dlg.multi_box.isVisible() is False  # przed pokazaniem okna nadrzędnego
    dlg.show()
    assert dlg.multi_box.isVisible() is True
    assert dlg.saturation.isVisible() is True
    dlg.operation.setCurrentIndex(dlg.operation.findData("filter"))
    assert dlg.kernel_box.isVisible() is True
    assert dlg.border_box.isVisible() is True
    assert "Maska 3×3" in dlg.kernel_preview.text()
    assert not hasattr(dlg, "help")
    assert dlg.saturation.text() == "Wysycenie (0-255)"
    assert "OpenCV" not in dlg.windowTitle()
    assert "cv2." not in " ".join(dlg.operation.itemText(i) for i in range(dlg.operation.count()))


def test_lab2_dialog_refreshes_new_operands(qtbot):
    doc = ImageDocument(pixels=np.zeros((10, 10), dtype=np.uint8))
    dlg = Lab2Window(doc, [doc])
    qtbot.addWidget(dlg)
    assert dlg.peer.count() == 0
    b = ImageDocument(pixels=np.zeros((10, 10), dtype=np.uint8))
    dlg.refresh_documents([doc, b])
    assert dlg.peer.count() == 1
