"""Niemodalne narzędzie LAB 2 powiązane z jednym obrazem źródłowym.

Interfejs ma stały nagłówek i stopkę. Tylko środek formularza może
być przewijany, więc zmiana operacji nie przesuwa przycisków akcji.
"""

from __future__ import annotations

from collections.abc import Sequence
from uuid import UUID

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QResizeEvent
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QFormLayout,
    QFrame,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from apo.algorithms.filters import get_kernel
from apo.domain.image_document import ImageDocument


class Lab2Window(QDialog):
    requested = Signal(object, str, object)  # document UUID, operator key, params

    OPERATIONS = (
        ("Arytmetyka - dodaj 2-5 obrazów", "add_images"),
        ("Arytmetyka - dodaj liczbę całkowitą", "add_const"),
        ("Arytmetyka - pomnóż przez liczbę całkowitą", "mul_const"),
        ("Arytmetyka - różnica A - B", "diff"),
        ("Arytmetyka - różnica bezwzględna |A - B|", "abs_diff"),
        ("Logika - NOT", "not"),
        ("Logika - AND", "and"),
        ("Logika - OR", "or"),
        ("Logika - XOR", "xor"),
        ("Maska binarna 0/1 → maska 8-bit 0/255", "mask_8"),
        ("Maska 8-bit 0/255 → maska binarna 0/1", "mask_bin"),
        ("Wygładzanie", "smooth"),
        ("Wyostrzanie", "sharpen"),
        ("Kirsch - detekcja kierunkowa", "kirsch"),
        ("Sobel - detekcja krawędzi", "sobel"),
        ("Mediana - wybierz rozmiar", "median"),
        ("Canny - detekcja krawędzi", "canny"),
    )

    FILTER_VARIANTS = {
        "smooth": (
            ("Uśrednianie 3×3", "mean"),
            ("Uśrednianie ważone 3×3", "weighted"),
            ("Gauss 3×3", "gaussian"),
        ),
        "sharpen": (
            ("Laplasjan podstawowy 3×3", "laplace4"),
            ("Laplasjan jedynkowy 3×3", "laplace8"),
            ("Laplasjan-Gauss 5×5", "laplace_gauss"),
        ),
        "kirsch": (
            ("N - północ ↑", "kirsch_n"),
            ("NE - północny wschód ↗", "kirsch_ne"),
            ("E - wschód →", "kirsch_e"),
            ("SE - południowy wschód ↘", "kirsch_se"),
            ("S - południe ↓", "kirsch_s"),
            ("SW - południowy zachód ↙", "kirsch_sw"),
            ("W - zachód ←", "kirsch_w"),
            ("NW - północny zachód ↖", "kirsch_nw"),
        ),
        "sobel": (
            ("Moduł Gx i Gy - wszystkie krawędzie", "magnitude"),
            ("Gx - krawędzie pionowe", "sobel_x"),
            ("Gy - krawędzie poziome", "sobel_y"),
        ),
    }
    PEER_OPERATIONS = ("diff", "abs_diff", "and", "or", "xor")

    def __init__(self, source: ImageDocument, documents: Sequence[ImageDocument]) -> None:
        super().__init__(None)
        self.document_id: UUID = source.document_id
        self._source_name = source.name
        self._source_shape = source.pixels.shape
        self._filter_operation = ""
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.setWindowTitle(f"LAB 2 - operacje na obrazach - {source.name}")
        self.resize(640, 615)
        self.setMinimumSize(500, 455)
        self._build(source, documents)
        self._refresh()

    def select_operation(self, key: str) -> None:
        index = self.operation.findData(key)
        if index >= 0:
            self.operation.setCurrentIndex(index)

    def _build(self, source: ImageDocument, documents: Sequence[ImageDocument]) -> None:
        root = QVBoxLayout(self)
        root.setContentsMargins(18, 16, 18, 16)
        root.setSpacing(12)

        # Nagłówek nie zmienia wysokości nawet przy długiej nazwie obrazu.
        title = QLabel("Operacja")
        title.setStyleSheet("font-weight: 600;")
        root.addWidget(title)
        self.operation = QComboBox()
        self.operation.setMinimumHeight(34)
        for label, key in self.OPERATIONS:
            self.operation.addItem(label, key)
        root.addWidget(self.operation)

        source_frame = QFrame()
        source_frame.setFrameShape(QFrame.Shape.StyledPanel)
        source_frame.setFixedHeight(48)
        source_row = QHBoxLayout(source_frame)
        source_row.setContentsMargins(10, 5, 10, 5)
        source_row.setSpacing(10)
        source_title = QLabel("Obraz A")
        source_title.setStyleSheet("font-weight: 600;")
        source_row.addWidget(source_title)
        self.source_text = QLabel()
        self.source_text.setWordWrap(False)
        self.source_text.setFixedHeight(24)
        self.source_text.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
        self.source_text.setToolTip(self._source_name)
        source_row.addWidget(self.source_text, 1)
        dimensions = QLabel(f"{source.width} × {source.height}")
        source_row.addWidget(dimensions)
        root.addWidget(source_frame)

        # Wysokość okna i położenie przycisków nie zależą od widocznych pól.
        self.content_scroll = QScrollArea()
        self.content_scroll.setWidgetResizable(True)
        self.content_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.content_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        root.addWidget(self.content_scroll, 1)
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 3, 6, 3)
        content_layout.setSpacing(12)
        self.content_scroll.setWidget(content)

        self.operand_section = QGroupBox("Dodatkowe obrazy")
        operands = QVBoxLayout(self.operand_section)
        operands.setContentsMargins(12, 12, 12, 10)
        operands.setSpacing(6)

        self.multi_box = QWidget()
        multi_layout = QVBoxLayout(self.multi_box)
        multi_layout.setContentsMargins(0, 0, 0, 0)
        multi_layout.setSpacing(4)
        multi_layout.addWidget(QLabel("Wybierz 1-4 dodatkowe obrazy:"))
        self.others = QListWidget()
        self.others.setSelectionMode(QListWidget.SelectionMode.MultiSelection)
        self.others.setMinimumHeight(55)
        self.others.setMaximumHeight(87)
        multi_layout.addWidget(self.others)
        operands.addWidget(self.multi_box)

        self.peer_box = QWidget()
        peer_layout = QFormLayout(self.peer_box)
        peer_layout.setContentsMargins(0, 0, 0, 0)
        self.peer = QComboBox()
        peer_layout.addRow("Obraz B:", self.peer)
        operands.addWidget(self.peer_box)

        self.operand_hint = QLabel("Otwórz drugi obraz szary o takim samym rozmiarze.")
        self.operand_hint.setWordWrap(True)
        operands.addWidget(self.operand_hint)
        content_layout.addWidget(self.operand_section)

        self.params_section = QGroupBox("Parametry")
        parameters = QVBoxLayout(self.params_section)
        parameters.setContentsMargins(12, 12, 12, 12)
        parameters.setSpacing(8)

        self.scalar_box = QWidget()
        scalar_layout = QFormLayout(self.scalar_box)
        scalar_layout.setContentsMargins(0, 0, 0, 0)
        self.constant = QSpinBox()
        self.constant.setRange(-1000, 1000)
        self.constant.setValue(2)
        scalar_layout.addRow("Liczba całkowita:", self.constant)
        parameters.addWidget(self.scalar_box)

        self.saturation = QCheckBox("Wysycenie (0-255)")
        self.saturation.setChecked(True)
        parameters.addWidget(self.saturation)

        self.difference_box = QWidget()
        difference_layout = QFormLayout(self.difference_box)
        difference_layout.setContentsMargins(0, 0, 0, 0)
        self.difference_order = QComboBox()
        self.difference_order.addItem("A - B", False)
        self.difference_order.addItem("B - A", True)
        difference_layout.addRow("Kolejność:", self.difference_order)
        self.difference_view = QComboBox()
        self.difference_view.addItem("Ze znakiem (0 = szarość 128)", True)
        self.difference_view.addItem("Klasyczna (ujemne wartości = czarny)", False)
        self.difference_view.setToolTip(
            "Ciemniejsze piksele oznaczają różnicę ujemną, a jaśniejsze dodatnią."
        )
        difference_layout.addRow("Wynik:", self.difference_view)
        parameters.addWidget(self.difference_box)

        self.kernel_box = QWidget()
        kernel_layout = QVBoxLayout(self.kernel_box)
        kernel_layout.setContentsMargins(0, 0, 0, 0)
        kernel_layout.setSpacing(4)
        self.kernel = QComboBox()
        variants = QFormLayout()
        self.kernel_label = QLabel("Maska:")
        self.kernel_label.setBuddy(self.kernel)
        variants.addRow(self.kernel_label, self.kernel)
        self.center_weight = QSpinBox()
        self.center_weight.setRange(0, 255)
        self.center_weight.setValue(2)
        variants.addRow("Waga środka k:", self.center_weight)
        self.variant_fields = variants
        kernel_layout.addLayout(variants)
        self.kernel_preview = QLabel()
        self.kernel_preview.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.kernel_preview.setStyleSheet("font-family: Consolas, monospace; padding: 4px;")
        kernel_layout.addWidget(self.kernel_preview)
        parameters.addWidget(self.kernel_box)

        self.border_box = QWidget()
        self.border_layout = QFormLayout(self.border_box)
        self.border_layout.setContentsMargins(0, 0, 0, 0)
        self.border = QComboBox()
        self.border.addItem("Stała wartość na brzegu wejścia", "constant_input")
        self.border.addItem("Stała wartość na brzegu wyniku", "constant_output")
        self.border.addItem("Odbicie lustrzane", "reflect")
        self.border.setCurrentIndex(2)
        self.border.setToolTip("Uzupełnienie brakujących pikseli lub ramki wyniku.")
        self.border_value = QSpinBox()
        self.border_value.setRange(0, 255)
        self.border_layout.addRow("Brzegi:", self.border)
        self.border_layout.addRow("Wartość n:", self.border_value)
        parameters.addWidget(self.border_box)

        self.median_box = QWidget()
        median_layout = QFormLayout(self.median_box)
        median_layout.setContentsMargins(0, 0, 0, 0)
        self.median_size = QComboBox()
        for size in (3, 5, 7, 9):
            self.median_size.addItem(f"{size} × {size}", size)
        median_layout.addRow("Okno mediany:", self.median_size)
        parameters.addWidget(self.median_box)

        self.canny_box = QWidget()
        canny_layout = QFormLayout(self.canny_box)
        canny_layout.setContentsMargins(0, 0, 0, 0)
        self.canny_low = QSpinBox()
        self.canny_high = QSpinBox()
        for ctrl in (self.canny_low, self.canny_high):
            ctrl.setRange(0, 255)
        self.canny_low.setValue(50)
        self.canny_high.setValue(150)
        canny_layout.addRow("Próg niski:", self.canny_low)
        canny_layout.addRow("Próg wysoki:", self.canny_high)
        parameters.addWidget(self.canny_box)

        parameters.addStretch(1)
        content_layout.addWidget(self.params_section)
        content_layout.addStretch(1)

        # Stopka jest zawsze na dole okna, niezależnie od wyboru operacji.
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setFrameShadow(QFrame.Shadow.Sunken)
        root.addWidget(separator)
        actions = QHBoxLayout()
        actions.setContentsMargins(0, 0, 0, 0)
        actions.addStretch(1)
        close = QPushButton("Zamknij")
        close.setMinimumHeight(34)
        close.clicked.connect(self.close)
        actions.addWidget(close)
        self.apply = QPushButton("Wykonaj - nowy obraz")
        self.apply.setMinimumHeight(34)
        self.apply.clicked.connect(self._emit)
        actions.addWidget(self.apply)
        root.addLayout(actions)

        self.refresh_documents(documents)
        self.operation.currentIndexChanged.connect(self._refresh)
        self.kernel.currentIndexChanged.connect(self._update_kernel_preview)
        self.center_weight.valueChanged.connect(self._update_kernel_preview)
        self.border.currentIndexChanged.connect(self._refresh_border_value)
        self.peer.currentIndexChanged.connect(self._refresh_apply)
        self.others.itemSelectionChanged.connect(self._refresh_apply)
        self._update_source_caption()

    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        self._update_source_caption()

    def _update_source_caption(self) -> None:
        if not hasattr(self, "source_text"):
            return
        text = self.source_text.fontMetrics().elidedText(
            self._source_name,
            Qt.TextElideMode.ElideMiddle,
            max(70, self.source_text.width() - 8),
        )
        self.source_text.setText(text)

    def refresh_documents(self, documents: Sequence[ImageDocument]) -> None:
        """Przeładuj operandy po otwarciu kolejnych obrazów, nie gubiąc wyboru."""
        selected = {item.data(Qt.ItemDataRole.UserRole) for item in self.others.selectedItems()}
        peer_id = self.peer.currentData()
        peers = (
            doc
            for doc in documents
            if doc.document_id != self.document_id and doc.pixels.shape == self._source_shape
        )
        self.others.blockSignals(True)
        self.peer.blockSignals(True)
        try:
            self.others.clear()
            self.peer.clear()
            for doc in peers:
                caption = f"{doc.name} - {doc.width} × {doc.height}"
                item = QListWidgetItem(caption)
                item.setData(Qt.ItemDataRole.UserRole, doc.document_id)
                self.others.addItem(item)
                if doc.document_id in selected:
                    item.setSelected(True)
                self.peer.addItem(caption, doc.document_id)
                if doc.document_id == peer_id:
                    self.peer.setCurrentIndex(self.peer.count() - 1)
        finally:
            self.others.blockSignals(False)
            self.peer.blockSignals(False)
        self._refresh_apply()

    def _refresh_apply(self, *_args: object) -> None:
        key = self.operation.currentData()
        has_peer = self.peer.count() > 0
        self.operand_hint.setVisible(not has_peer)
        if key == "add_images":
            valid = 1 <= len(self.others.selectedItems()) <= 4
        elif key in self.PEER_OPERATIONS:
            valid = has_peer
        else:
            valid = True
        self.apply.setEnabled(valid)

    def _refresh_border_value(self, *args: object) -> None:
        del args
        self.border_layout.setRowVisible(self.border_value, self.border.currentData() != "reflect")

    def _update_kernel_preview(self, *args: object) -> None:
        del args
        variant = self.kernel.currentData()
        self.variant_fields.setRowVisible(self.center_weight, variant == "weighted")
        if variant is None:
            self.kernel_preview.clear()
            return

        def render(name: str, heading: str) -> str:
            matrix = get_kernel(name, center_weight=self.center_weight.value())
            rows = ["  ".join(f"{value:3.0f}" for value in row) for row in matrix]
            if self._filter_operation == "smooth":
                rows.append(f"Dzielnik: {int(matrix.sum())}")
            return "\n".join((heading, *rows))

        if variant == "magnitude":
            self.kernel_preview.setText(
                render("sobel_x", "Maska Gx") + "\n\n" + render("sobel_y", "Maska Gy")
            )
        else:
            size = 5 if variant == "laplace_gauss" else 3
            self.kernel_preview.setText(render(variant, f"Maska {size}×{size}"))

    def _refresh(self, *args: object) -> None:
        del args
        key = str(self.operation.currentData())
        multi = key == "add_images"
        peer = key in self.PEER_OPERATIONS
        self.operand_section.setVisible(multi or peer)
        self.multi_box.setVisible(multi)
        self.peer_box.setVisible(peer)

        self.scalar_box.setVisible(key in ("add_const", "mul_const"))
        self.saturation.setVisible(key in ("add_images", "add_const", "mul_const"))
        self.difference_box.setVisible(key == "diff")
        variants = self.FILTER_VARIANTS.get(key, ())
        if key != self._filter_operation:
            self._filter_operation = key
            self.kernel.blockSignals(True)
            self.kernel.clear()
            for label, variant in variants:
                self.kernel.addItem(label, variant)
            self.kernel.blockSignals(False)
            self.kernel_label.setText("Kierunek:" if key == "kirsch" else "Wariant:")
            self._update_kernel_preview()
        self.kernel_box.setVisible(bool(variants))
        self.border_box.setVisible(bool(variants) or key == "median")
        self.median_box.setVisible(key == "median")
        self.canny_box.setVisible(key == "canny")
        # Sekcja parametrów znika w całości, gdy wybrana operacja ich nie wymaga.
        # Obszar przewijany pozostaje w układzie, żeby nie przesuwać stopki.
        needs_params = bool(variants) or key in (
            "add_images",
            "add_const",
            "mul_const",
            "diff",
            "median",
            "canny",
        )
        self.params_section.setVisible(needs_params)
        self._refresh_border_value()
        self._refresh_apply()
        self.content_scroll.verticalScrollBar().setValue(0)

    def _emit(self) -> None:
        key = str(self.operation.currentData())
        params: dict[str, object] = {
            "constant": self.constant.value(),
            "saturation": self.saturation.isChecked(),
            "kernel": self.kernel.currentData(),
            "center_weight": self.center_weight.value(),
            "signed_view": self.difference_view.currentData(),
            "reverse": self.difference_order.currentData(),
            "border": self.border.currentData(),
            "border_value": self.border_value.value(),
            "median_size": self.median_size.currentData(),
            "low": self.canny_low.value(),
            "high": self.canny_high.value(),
        }
        if key == "add_images":
            identifiers = [
                item.data(Qt.ItemDataRole.UserRole) for item in self.others.selectedItems()
            ]
            if not 1 <= len(identifiers) <= 4:
                QMessageBox.warning(
                    self, "Wybór operandów", "Wybierz 1-4 dodatkowe obrazy (łącznie 2-5)."
                )
                return
            params["others"] = identifiers
        if key in self.PEER_OPERATIONS:
            if self.peer.count() == 0:
                QMessageBox.warning(
                    self, "Wybór operandów", "Otwórz drugi obraz przed wykonaniem operacji."
                )
                return
            params["other"] = self.peer.currentData()
        self.requested.emit(self.document_id, key, params)
