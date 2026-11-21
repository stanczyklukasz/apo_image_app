"""Modalne parametry morfologii LAB3 dla konkretnego dokumentu."""

from uuid import UUID

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFontDatabase, QResizeEvent
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from apo.algorithms.morphology import structuring_element
from apo.domain.image_document import ImageDocument


class Lab3Window(QDialog):
    requested = Signal(object, str, str)  # document UUID, operation, element

    OPERATIONS = (
        ("Erozja", "erode"),
        ("Dylacja", "dilate"),
        ("Otwarcie", "opening"),
        ("Zamknięcie", "closing"),
    )
    ELEMENTS = (("Krzyż 5x5", "cross"), ("Prostokąt 5x5", "rectangle"))

    def __init__(self, source: ImageDocument, parent: QWidget) -> None:
        super().__init__(parent)
        self.document_id: UUID = source.document_id
        self._source_name = source.name
        self.setWindowTitle("Lab 3 - morfologia")
        self.setWindowModality(Qt.WindowModality.WindowModal)
        self.resize(540, 460)
        self.setMinimumSize(420, 360)
        root = QVBoxLayout(self)
        root.setContentsMargins(18, 16, 18, 16)
        root.setSpacing(12)

        self.operation = QComboBox()
        self.operation.setAccessibleName("Operacja")
        for label, key in self.OPERATIONS:
            self.operation.addItem(label, key)
        header = QFormLayout()
        header.addRow("Operacja", self.operation)
        self.source_text = QLabel()
        self.source_text.setFixedHeight(24)
        self.source_text.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
        self.source_text.setToolTip(source.name)
        header.addRow("Obraz A", self.source_text)
        root.addLayout(header)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        parameters = QGroupBox("Parametry")
        parameters_layout = QFormLayout(parameters)
        self.element = QComboBox()
        self.element.setAccessibleName("Element strukturalny")
        for label, key in self.ELEMENTS:
            self.element.addItem(label, key)
        parameters_layout.addRow("Element strukturalny", self.element)
        self.kernel_preview = QLabel()
        self.kernel_preview.setFont(QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont))
        self.kernel_preview.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        parameters_layout.addRow(self.kernel_preview)
        content_layout.addWidget(parameters)
        content_layout.addStretch()
        self.content_scroll = QScrollArea()
        self.content_scroll.setWidgetResizable(True)
        self.content_scroll.setWidget(content)
        root.addWidget(self.content_scroll, 1)

        footer = QHBoxLayout()
        self.apply = QPushButton("Wykonaj - nowy obraz")
        self.apply.setDefault(True)
        self.apply.clicked.connect(self._submit)
        footer.addWidget(self.apply)
        close = QPushButton("Zamknij")
        close.clicked.connect(self.reject)
        footer.addWidget(close)
        root.addLayout(footer)
        self.element.currentIndexChanged.connect(self._update_kernel_preview)
        self._update_kernel_preview()
        self._update_source_caption()

    def _update_kernel_preview(self, _index: int = 0) -> None:
        matrix = structuring_element(str(self.element.currentData()))
        rows = [" ".join(str(int(value)) for value in row) for row in matrix]
        self.kernel_preview.setText(
            "Podgląd maski:\n" + "\n".join(rows)
        )

    def resizeEvent(self, event: QResizeEvent) -> None:
        super().resizeEvent(event)
        self._update_source_caption()

    def _update_source_caption(self) -> None:
        self.source_text.setText(
            self.source_text.fontMetrics().elidedText(
                self._source_name,
                Qt.TextElideMode.ElideMiddle,
                max(50, self.source_text.width() - 8),
            )
        )

    def _submit(self) -> None:
        self.requested.emit(
            self.document_id, str(self.operation.currentData()), str(self.element.currentData())
        )
        self.accept()
