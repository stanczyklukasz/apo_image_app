"""Niemodalny formularz parametrów progowania adaptacyjnego LAB3."""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QDoubleSpinBox,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
)

from apo.domain.image_document import ImageDocument


class AdaptiveThresholdWindow(QDialog):
    requested = Signal(object, str, int, float, bool)

    def __init__(self, document: ImageDocument) -> None:
        super().__init__(None)
        self.document_id = document.document_id
        self.setWindowTitle("Progowanie adaptacyjne")
        self.resize(360, 230)

        layout = QVBoxLayout(self)
        source = QLabel(f"Obraz źródłowy: {document.name}")
        source.setWordWrap(True)
        layout.addWidget(source)

        fields = QFormLayout()
        self.method = QComboBox()
        self.method.addItem("Średnia lokalna", "mean")
        self.method.addItem("Gauss", "gaussian")
        fields.addRow("&Metoda", self.method)

        self.block_size = QSpinBox()
        self.block_size.setRange(3, 255)
        self.block_size.setSingleStep(2)
        self.block_size.setValue(11)
        fields.addRow("&Rozmiar okna (px)", self.block_size)

        self.c = QDoubleSpinBox()
        self.c.setRange(-256, 256)
        self.c.setValue(5)
        self.c.setToolTip("Wartość odejmowana od średniej lokalnej.")
        fields.addRow("&C", self.c)

        self.inverse = QCheckBox("Odwróć maskę (ciemny obiekt)")
        fields.addRow(self.inverse)
        layout.addLayout(fields)

        self.validation = QLabel("Wpisz nieparzysty rozmiar okna, np. 3, 5 lub 11.")
        self.validation.setWordWrap(True)
        layout.addWidget(self.validation)

        buttons = QHBoxLayout()
        self.apply = QPushButton("Wykonaj - nowy obraz")
        self.apply.setDefault(True)
        self.apply.clicked.connect(self._submit)
        buttons.addWidget(self.apply)
        close = QPushButton("Zamknij")
        close.clicked.connect(self.close)
        buttons.addWidget(close)
        layout.addLayout(buttons)

        self.block_size.valueChanged.connect(self._refresh)
        self._refresh()

    def _refresh(self) -> None:
        valid = self.block_size.value() % 2 == 1
        self.validation.setVisible(not valid)
        self.apply.setEnabled(valid)

    def _submit(self) -> None:
        self.requested.emit(
            self.document_id,
            str(self.method.currentData()),
            self.block_size.value(),
            self.c.value(),
            self.inverse.isChecked(),
        )
