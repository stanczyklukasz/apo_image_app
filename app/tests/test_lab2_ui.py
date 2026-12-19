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
    assert dlg.operation.count() == 17
    assert dlg.peer.count() == 1
    assert dlg.kernel.count() == 0
    assert dlg.border.count() == 3
    assert dlg.median_size.count() == 4
    dlg.operation.setCurrentIndex(dlg.operation.findData("add_images"))
    assert dlg.multi_box.isVisible() is False  # przed pokazaniem okna nadrzędnego
    dlg.show()
    assert dlg.multi_box.isVisible() is True
    assert dlg.saturation.isVisible() is True
    dlg.select_operation("smooth")
    assert dlg.kernel_box.isVisible() is True
    assert dlg.border_box.isVisible() is True
    assert "Maska 3×3" in dlg.kernel_preview.text()
    assert not hasattr(dlg, "help")
    assert dlg.saturation.text() == "Wysycenie (0-255)"
    assert dlg.windowTitle() == "Operacje na obrazie - A"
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
    for key in ("smooth", "sharpen", "diff", "add_const", "median", "canny", "not", "add_images"):
        dlg.operation.setCurrentIndex(dlg.operation.findData(key))
        QApplication.processEvents()
        assert dlg.apply.mapTo(dlg, dlg.apply.rect().topLeft()).y() == footer_y
        assert dlg.source_text.mapTo(dlg, dlg.source_text.rect().topLeft()).y() == source_y
        assert dlg.source_text.height() == 24


def test_lab2_dialog_operands_only_for_multi_image_operations(qtbot):
    doc = ImageDocument(pixels=np.zeros((20, 20), dtype=np.uint8), title="A")
    other = ImageDocument(pixels=np.zeros((20, 20), dtype=np.uint8), title="B")
    dlg = Lab2Window(doc, [doc, other])
    qtbot.addWidget(dlg)
    dlg.show()

    for key in ("add_images", "diff", "abs_diff", "and", "or", "xor"):
        dlg.operation.setCurrentIndex(dlg.operation.findData(key))
        assert dlg.operand_section.isVisible()

    for key in (
        "not",
        "add_const",
        "mul_const",
        "smooth",
        "sharpen",
        "kirsch",
        "sobel",
        "median",
        "canny",
    ):
        dlg.operation.setCurrentIndex(dlg.operation.findData(key))
        assert not dlg.operand_section.isVisible()


def test_lab2_dialog_fixed_order_and_visible_parameters(qtbot):
    doc = ImageDocument(pixels=np.zeros((10, 10), dtype=np.uint8), title="A")
    dlg = Lab2Window(doc, [doc])
    qtbot.addWidget(dlg)
    dlg.show()

    def top(widget):
        return widget.mapTo(dlg, widget.rect().topLeft()).y()

    assert top(dlg.operation) < top(dlg.source_text) < top(dlg.content_scroll) < top(dlg.apply)
    assert dlg.apply.text() == "Wykonaj - nowy obraz"
    assert dlg.source_text.toolTip() == doc.name
    dlg.select_operation("smooth")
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

    no_params = ("abs_diff", "not", "and", "or", "xor", "mask_8", "mask_bin")
    for key in no_params:
        dlg.operation.setCurrentIndex(dlg.operation.findData(key))
        assert not dlg.params_section.isVisible(), key
        assert "Brak dodatkowych parametrów" not in [
            label.text() for label in dlg.findChildren(QLabel)
        ]

    with_params = (
        "diff",
        "add_images",
        "add_const",
        "mul_const",
        "smooth",
        "sharpen",
        "kirsch",
        "sobel",
        "median",
        "canny",
    )
    for key in with_params:
        dlg.operation.setCurrentIndex(dlg.operation.findData(key))
        assert dlg.params_section.isVisible(), key


def test_lab2_filter_variants_show_required_controls_and_real_matrices(qtbot):
    source = ImageDocument(pixels=np.zeros((20, 20), dtype=np.uint8), title="A")
    dialog = Lab2Window(source, [source])
    qtbot.addWidget(dialog)
    dialog.show()

    dialog.select_operation("smooth")
    assert dialog.kernel.count() == 3 and not dialog.center_weight.isVisible()
    dialog.kernel.setCurrentIndex(dialog.kernel.findData("weighted"))
    dialog.center_weight.setValue(4)
    assert dialog.center_weight.isVisible()
    assert "Dzielnik: 12" in dialog.kernel_preview.text()
    dialog.select_operation("sharpen")
    dialog.kernel.setCurrentIndex(dialog.kernel.findData("laplace_gauss"))
    assert not dialog.center_weight.isVisible() and "Maska 5×5" in dialog.kernel_preview.text()
    dialog.select_operation("kirsch")
    assert dialog.kernel.count() == 8 and dialog.kernel_label.text() == "Kierunek:"
    dialog.select_operation("sobel")
    assert dialog.kernel.count() == 3
    assert "Maska Gx" in dialog.kernel_preview.text() and "Maska Gy" in dialog.kernel_preview.text()
    assert not dialog.canny_box.isVisible() and not dialog.border_value.isVisible()
    dialog.border.setCurrentIndex(dialog.border.findData("constant_output"))
    assert dialog.border_value.isVisible()


def test_lab2_excludes_incompatible_operands_and_preserves_selection(qtbot):
    source = ImageDocument(pixels=np.zeros((10, 10), dtype=np.uint8))
    wrong_size = ImageDocument(pixels=np.zeros((9, 10), dtype=np.uint8))
    rgb = ImageDocument(pixels=np.zeros((10, 10, 3), dtype=np.uint8))
    valid = ImageDocument(pixels=np.zeros((10, 10), dtype=np.uint8), title="B")
    dialog = Lab2Window(source, [source, wrong_size, rgb])
    qtbot.addWidget(dialog)
    dialog.show()
    dialog.select_operation("diff")
    assert not dialog.apply.isEnabled() and dialog.operand_hint.isVisible()
    dialog.refresh_documents([source, valid, wrong_size])
    assert dialog.apply.isEnabled() and dialog.peer.currentData() == valid.document_id
    extra = ImageDocument(pixels=np.zeros((10, 10), dtype=np.uint8), title="C")
    dialog.refresh_documents([source, extra, valid])
    assert dialog.peer.currentData() == valid.document_id
