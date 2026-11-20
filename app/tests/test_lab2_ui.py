"""LAB 2: test okna parametrów (wymaga PySide6, pytest-qt oraz Windows smoke)."""

import numpy as np

from PySide6.QtWidgets import QLabel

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


def test_lab2_dialog_keeps_header_and_footer_stable(qtbot):
    """Przełączanie operacji nie może przestawiać przycisków i obrazu A."""
    from PySide6.QtWidgets import QApplication

    doc = ImageDocument(pixels=np.zeros((20, 20), dtype=np.uint8), title="A")
    other = ImageDocument(pixels=np.zeros((20, 20), dtype=np.uint8), title="B")
    dlg = Lab2Window(doc, [doc, other])
    qtbot.addWidget(dlg)
    dlg.show()
    QApplication.processEvents()

    footer_y = dlg.apply.mapTo(dlg, dlg.apply.rect().topLeft()).y()
    source_y = dlg.source_text.mapTo(dlg, dlg.source_text.rect().topLeft()).y()
    for key in ("filter", "diff", "add_const", "median", "canny", "not", "add_images"):
        dlg.operation.setCurrentIndex(dlg.operation.findData(key))
        QApplication.processEvents()
        assert dlg.apply.mapTo(dlg, dlg.apply.rect().topLeft()).y() == footer_y
        assert dlg.source_text.mapTo(dlg, dlg.source_text.rect().topLeft()).y() == source_y
        assert dlg.source_text.height() == 24


def test_lab2_dialog_refresh_button_only_for_multi_image_operations(qtbot):
    doc = ImageDocument(pixels=np.zeros((20, 20), dtype=np.uint8), title="A")
    other = ImageDocument(pixels=np.zeros((20, 20), dtype=np.uint8), title="B")
    dlg = Lab2Window(doc, [doc, other])
    qtbot.addWidget(dlg)
    dlg.show()

    for key in ("add_images", "diff", "abs_diff", "and", "or", "xor"):
        dlg.operation.setCurrentIndex(dlg.operation.findData(key))
        assert dlg.operand_section.isVisible()
        assert dlg.refresh_button.isVisible()

    for key in ("not", "add_const", "mul_const", "filter", "sobel_gradient", "median", "canny"):
        dlg.operation.setCurrentIndex(dlg.operation.findData(key))
        assert not dlg.operand_section.isVisible()
        assert not dlg.refresh_button.isVisible()


def test_lab2_dialog_fixed_order_and_visible_parameters(qtbot):
    doc = ImageDocument(pixels=np.zeros((10, 10), dtype=np.uint8), title="A")
    dlg = Lab2Window(doc, [doc])
    qtbot.addWidget(dlg)
    dlg.show()
    top = lambda widget: widget.mapTo(dlg, widget.rect().topLeft()).y()
    assert top(dlg.operation) < top(dlg.source_text) < top(dlg.content_scroll) < top(dlg.apply)
    assert dlg.apply.text() == "Wykonaj - nowy obraz"
    assert dlg.source_text.toolTip() == doc.name
    dlg.operation.setCurrentIndex(dlg.operation.findData("filter"))
    assert dlg.kernel_box.isVisible()
    assert dlg.border_box.isVisible()
    assert dlg.params_section.isVisible()
    dlg.operation.setCurrentIndex(dlg.operation.findData("not"))
    assert not dlg.params_section.isVisible()
    assert not dlg.border_box.isVisible()


def test_lab2_dialog_hides_empty_parameters_section(qtbot):
    """Dla operacji bez parametrów nie może być pustej ramki ani komunikatu."""
    doc = ImageDocument(pixels=np.zeros((20, 20), dtype=np.uint8), title="A")
    peer = ImageDocument(pixels=np.zeros((20, 20), dtype=np.uint8), title="B")
    dlg = Lab2Window(doc, [doc, peer])
    qtbot.addWidget(dlg)
    dlg.show()

    no_params = ("diff", "abs_diff", "not", "and", "or", "xor", "mask_8", "mask_bin")
    for key in no_params:
        dlg.operation.setCurrentIndex(dlg.operation.findData(key))
        assert not dlg.params_section.isVisible(), key
        assert "Brak dodatkowych parametrów" not in [
            label.text() for label in dlg.findChildren(QLabel)
        ]

    with_params = ("add_images", "add_const", "mul_const", "filter", "sobel_gradient", "median", "canny")
    for key in with_params:
        dlg.operation.setCurrentIndex(dlg.operation.findData(key))
        assert dlg.params_section.isVisible(), key
