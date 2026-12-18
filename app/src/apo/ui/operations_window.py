"""Niemodalne parametry operacji punktowych powiązane z dokumentem."""

from uuid import UUID

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
)

from apo.domain.image_document import ImageDocument


class OperationsWindow(QDialog):
    requested = Signal(object, str, object)  # document_id, operation_key, params

    def __init__(self, document: ImageDocument, *, manual_stretch: bool = False) -> None:
        super().__init__(None)
        self.document_id: UUID = document.document_id
        self._manual_stretch = manual_stretch
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.resize(440, 230 if manual_stretch else 330)
        title = "Rozciąganie histogramu" if manual_stretch else "Przekształcenia obrazu"
        self.setWindowTitle(f"{title} - {document.name}")
        layout = QVBoxLayout(self)
        layout.addWidget(
            QLabel(f"Obraz źródłowy: {document.name} ({document.width} × {document.height})")
        )
        self.operation = QComboBox(self)
        self.operation.addItem("Negacja", "negate")
        self.operation.addItem("Redukcja poziomów szarości (kwantyzacja)", "requantize")
        self.operation.addItem("Rozciąganie liniowe", "stretch")
        self.operation.addItem("Wyrównywanie histogramu (equalizacja)", "equalize")
        self.operation.addItem("Progowanie binarne (histogram)", "binary")
        self.operation.addItem("Progowanie odwrotne (histogram)", "inverse")
        if manual_stretch:
            self.operation.setCurrentIndex(self.operation.findData("stretch"))
            self.operation.hide()
        else:
            layout.addWidget(self.operation)
        form = QFormLayout()
        self.levels = QSpinBox(self)
        self.levels.setRange(2, 256)
        self.levels.setValue(4)
        self.auto = QCheckBox("Automatyczny zakres obrazu", self)
        self.auto.setChecked(not manual_stretch)
        if manual_stretch:
            self.levels.hide()
            self.auto.hide()
        else:
            form.addRow("Poziomy kwantyzacji:", self.levels)
            form.addRow(self.auto)
        self.source_min, self.source_max = QSpinBox(), QSpinBox()
        self.target_min, self.target_max = QSpinBox(), QSpinBox()
        bounds = (self.source_min, self.source_max, self.target_min, self.target_max)
        for field in bounds:
            field.setRange(0, 255)
        self.source_max.setValue(255)
        self.target_max.setValue(255)
        form.addRow("Zakres źródła od:", self.source_min)
        form.addRow("Zakres źródła do:", self.source_max)
        form.addRow("Zakres wyniku od:", self.target_min)
        form.addRow("Zakres wyniku do:", self.target_max)
        layout.addLayout(form)
        self.note = QLabel()
        self.note.setWordWrap(True)
        layout.addWidget(self.note)
        buttons = QHBoxLayout()
        apply_label = "Wykonaj - nowy obraz" if manual_stretch else "Wykonaj → nowy obraz"
        self.apply = QPushButton(apply_label)
        self.apply.clicked.connect(self._emit_request)
        buttons.addWidget(self.apply)
        close = QPushButton("Zamknij")
        close.clicked.connect(self.close)
        buttons.addWidget(close)
        layout.addLayout(buttons)
        if manual_stretch:
            self.setFocusProxy(self.source_min)
            for field in bounds:
                field.valueChanged.connect(self._refresh)
        else:
            self.operation.currentIndexChanged.connect(self._refresh)
            self.auto.toggled.connect(self._refresh)
        self._refresh()

    def _refresh(self, *unused: object) -> None:
        del unused
        if self._manual_stretch:
            message = ""
            if self.source_min.value() >= self.source_max.value():
                message = "Dolna granica zakresu źródła musi być mniejsza od górnej."
            elif self.target_min.value() >= self.target_max.value():
                message = "Dolna granica zakresu wyniku musi być mniejsza od górnej."
            self.note.setText(message)
            self.note.setVisible(bool(message))
            self.apply.setEnabled(not message)
            return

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
