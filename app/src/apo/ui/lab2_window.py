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

from apo.algorithms.filters import KERNELS, get_kernel
from apo.domain.image_document import ImageDocument


class Lab2Window(QDialog):
    refresh_requested = Signal()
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
        ("Konwolucja - wybierz maskę", "filter"),
        ("Sobel - moduł gradientu Gx/Gy", "sobel_gradient"),
        ("Mediana - wybierz rozmiar", "median"),
        ("Canny - detekcja krawędzi", "canny"),
    )

    KERNEL_LABELS = {
        "mean": "Wygładzanie - uśredniający 3×3",
        "weighted": "Wygładzanie - uśredniający z wagą 2 w środku",
        "gaussian": "Wygładzanie - Gauss 3×3",
        "laplace4": "Laplasjan - 4-sąsiedztwo",
        "laplace8": "Laplasjan - 8-sąsiedztwo",
        "laplace_sharp": "Wyostrzanie - Laplasjan z dodanym obrazem (5 w środku)",
        "sobel_x": "Sobel - maska Gx",
        "sobel_y": "Sobel - maska Gy",
        **{
            key: "Kirsch - kierunek " + key.split("_")[1].upper()
            for key in KERNELS
            if key.startswith("kirsch_")
        },
    }

    def __init__(self, source: ImageDocument, documents: Sequence[ImageDocument]) -> None:
        super().__init__(None)
        self.document_id: UUID = source.document_id
        self._source_name = source.name
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.setWindowTitle(f"LAB 2 - operacje na obrazach - {source.name}")
        self.resize(640, 615)
        self.setMinimumSize(500, 455)
        self._build(source, documents)
        self._refresh()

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
        self.operand_section.setMinimumHeight(185)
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

        self.refresh_button = QPushButton("Odśwież listę obrazów")
        self.refresh_button.clicked.connect(lambda *args: self.refresh_requested.emit())
        operands.addWidget(self.refresh_button, alignment=Qt.AlignmentFlag.AlignRight)
        content_layout.addWidget(self.operand_section)

        self.params_section = QGroupBox("Parametry")
        self.params_section.setMinimumHeight(238)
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

        self.kernel_box = QWidget()
        kernel_layout = QVBoxLayout(self.kernel_box)
        kernel_layout.setContentsMargins(0, 0, 0, 0)
        kernel_layout.setSpacing(4)
        self.kernel = QComboBox()
        for key in KERNELS:
            self.kernel.addItem(self.KERNEL_LABELS.get(key, key), key)
        kernel_layout.addWidget(self.kernel)
        self.kernel_preview = QLabel()
        self.kernel_preview.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.kernel_preview.setStyleSheet("font-family: Consolas, monospace; padding: 4px;")
        kernel_layout.addWidget(self.kernel_preview)
        parameters.addWidget(self.kernel_box)

        self.border_box = QWidget()
        border_layout = QFormLayout(self.border_box)
        border_layout.setContentsMargins(0, 0, 0, 0)
        self.border = QComboBox()
        self.border.addItem("Stała wartość na brzegu wejścia", "constant_input")
        self.border.addItem("Stała wartość na brzegu wyniku", "constant_output")
        self.border.addItem("Odbicie lustrzane", "reflect")
        self.border.setCurrentIndex(2)
        self.border_value = QSpinBox()
        self.border_value.setRange(0, 255)
        border_layout.addRow("Brzegi:", self.border)
        border_layout.addRow("Wartość n:", self.border_value)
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
        self.border.currentIndexChanged.connect(self._refresh_border_value)
        self._update_kernel_preview()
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
        selected = {
            item.data(Qt.ItemDataRole.UserRole) for item in self.others.selectedItems()
        }
        peer_id = self.peer.currentData()
        self.others.clear()
        self.peer.clear()
        for doc in documents:
            if doc.document_id == self.document_id:
                continue
            caption = f"{doc.name} - {doc.width} × {doc.height}"
            if doc.pixels.ndim != 2:
                caption += " (RGB/RGBA: niezgodny)"
            item = QListWidgetItem(caption)
            item.setData(Qt.ItemDataRole.UserRole, doc.document_id)
            self.others.addItem(item)
            if doc.document_id in selected:
                item.setSelected(True)
            self.peer.addItem(caption, doc.document_id)
            if doc.document_id == peer_id:
                self.peer.setCurrentIndex(self.peer.count() - 1)

    def _refresh_border_value(self, *args: object) -> None:
        del args
        self.border_value.setEnabled(self.border.currentData() != "reflect")

    def _update_kernel_preview(self, *args: object) -> None:
        del args
        matrix = get_kernel(str(self.kernel.currentData()))
        rendered = []
        for row in matrix:
            rendered.append("  ".join(f"{v:6.3g}" for v in row))
        self.kernel_preview.setText("Maska 3×3:\n" + "\n".join(rendered))

    def _refresh(self, *args: object) -> None:
        del args
        key = str(self.operation.currentData())
        multi = key == "add_images"
        peer = key in ("diff", "abs_diff", "and", "or", "xor")
        self.operand_section.setVisible(multi or peer)
        self.multi_box.setVisible(multi)
        self.peer_box.setVisible(peer)
        self.refresh_button.setVisible(multi or peer)

        self.scalar_box.setVisible(key in ("add_const", "mul_const"))
        self.saturation.setVisible(key in ("add_images", "add_const", "mul_const"))
        self.kernel_box.setVisible(key == "filter")
        self.border_box.setVisible(key in ("filter", "sobel_gradient", "median"))
        self.median_box.setVisible(key == "median")
        self.canny_box.setVisible(key == "canny")
        # Sekcja parametrów znika w całości, gdy wybrana operacja ich nie wymaga.
        # Obszar przewijany pozostaje w układzie, żeby nie przesuwać stopki.
        needs_params = key in (
            "add_images", "add_const", "mul_const", "filter", "sobel_gradient", "median", "canny"
        )
        self.params_section.setVisible(needs_params)
        self._refresh_border_value()
        self.content_scroll.verticalScrollBar().setValue(0)

    def _emit(self) -> None:
        key = str(self.operation.currentData())
        params: dict[str, object] = {
            "constant": self.constant.value(),
            "saturation": self.saturation.isChecked(),
            "kernel": self.kernel.currentData(),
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
        if key in ("diff", "abs_diff", "and", "or", "xor"):
            if self.peer.count() == 0:
                QMessageBox.warning(
                    self, "Wybór operandów", "Otwórz drugi obraz przed wykonaniem operacji."
                )
                return
            params["other"] = self.peer.currentData()
        self.requested.emit(self.document_id, key, params)
