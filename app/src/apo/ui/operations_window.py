"""Niemodalne parametry operacji punktowych LAB 1; kontekst dokumentu jest jawny."""

from uuid import UUID

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QDialog, QFormLayout, QHBoxLayout, QLabel,
    QPushButton, QSpinBox, QVBoxLayout,
)

from apo.domain.image_document import ImageDocument


class OperationsWindow(QDialog):
    requested = Signal(object, str, object)  # document_id, operation_key, params

    def __init__(self, document: ImageDocument) -> None:
        super().__init__(None)
        self.document_id: UUID = document.document_id
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.resize(440, 330)
        self.setWindowTitle(f"Przekształcenia obrazu - {document.name}")
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(f"Obraz źródłowy: {document.name} ({document.width} × {document.height})"))
        self.operation = QComboBox()
        self.operation.addItem("Negacja", "negate")
        self.operation.addItem("Redukcja poziomów szarości (kwantyzacja)", "requantize")
        self.operation.addItem("Rozciąganie liniowe", "stretch")
        self.operation.addItem("Wyrównywanie histogramu (equalizacja)", "equalize")
        self.operation.addItem("Progowanie binarne (histogram)", "binary")
        self.operation.addItem("Progowanie odwrotne (histogram)", "inverse")
        layout.addWidget(self.operation)
        form = QFormLayout()
        self.levels = QSpinBox()
        self.levels.setRange(2, 256)
        self.levels.setValue(4)
        form.addRow("Poziomy kwantyzacji:", self.levels)
        self.auto = QCheckBox("Automatyczny zakres obrazu")
        self.auto.setChecked(True)
        form.addRow(self.auto)
        self.source_min, self.source_max = QSpinBox(), QSpinBox()
        self.target_min, self.target_max = QSpinBox(), QSpinBox()
        for field in (self.source_min, self.source_max, self.target_min, self.target_max):
            field.setRange(0, 255)
        self.source_max.setValue(255)
        self.target_max.setValue(255)
        form.addRow("Zakres źródła od:", self.source_min)
        form.addRow("Zakres źródła do:", self.source_max)
        form.addRow("Zakres wyniku od:", self.target_min)
        form.addRow("Zakres wyniku do:", self.target_max)
        layout.addLayout(form)
        self.note = QLabel("Wynik powstaje w nowym oknie. Oryginalny obraz nie jest modyfikowany.")
        self.note.setWordWrap(True)
        layout.addWidget(self.note)
        buttons = QHBoxLayout()
        self.apply = QPushButton("Wykonaj → nowy obraz")
        self.apply.clicked.connect(self._emit_request)
        buttons.addWidget(self.apply)
        close = QPushButton("Zamknij")
        close.clicked.connect(self.close)
        buttons.addWidget(close)
        layout.addLayout(buttons)
        self.operation.currentIndexChanged.connect(self._refresh)
        self.auto.toggled.connect(self._refresh)
        self._refresh()

    def _refresh(self, *unused: object) -> None:
        del unused
        operation = self.operation.currentData()
        self.levels.setEnabled(operation == "requantize")
        self.auto.setEnabled(operation == "stretch")
        for field in (self.source_min, self.source_max):
            field.setEnabled(operation == "stretch" and not self.auto.isChecked())
        for field in (self.target_min, self.target_max):
            field.setEnabled(operation == "stretch")
        if operation in ("binary", "inverse"):
            self.note.setText("Do wyboru progu otworzy się widoczny histogram ze znacznikiem.")
        else:
            self.note.setText("Wynik powstaje w nowym oknie. Oryginalny obraz pozostaje bez zmian.")

    def _emit_request(self) -> None:
        key = self.operation.currentData()
        params = {
            "levels": self.levels.value(),
            "auto": self.auto.isChecked(),
            "source_min": self.source_min.value(),
            "source_max": self.source_max.value(),
            "target_min": self.target_min.value(),
            "target_max": self.target_max.value(),
        }
        self.requested.emit(self.document_id, key, params)
