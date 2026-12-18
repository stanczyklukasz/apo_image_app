"""Niemodalne ustawienie dwóch progów dla histogramu dokumentu."""

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
)

from apo.domain.image_document import ImageDocument
from apo.ui.histogram_plot import HistogramPlot


class ThresholdRangeWindow(QDialog):
    requested = Signal(object, int, int)

    def __init__(self, document: ImageDocument, counts: NDArray[np.int64]) -> None:
        super().__init__(None)
        self.document_id = document.document_id
        self.setWindowTitle(f"Progowanie dwoma progami - {document.name}")
        self.resize(540, 340)
        layout = QVBoxLayout(self)

        source = QLabel(f"Obraz źródłowy: {document.name}")
        source.setWordWrap(True)
        layout.addWidget(source)
        self.plot = HistogramPlot()
        self.plot.setAccessibleName("Histogram obrazu źródłowego")
        self.plot.set_counts(counts)
        layout.addWidget(self.plot, 1)

        fields = QFormLayout()
        self.lower_spin = QSpinBox()
        self.upper_spin = QSpinBox()
        self.lower_spin.setRange(0, 255)
        self.upper_spin.setRange(0, 255)
        self.upper_spin.setValue(255)
        fields.addRow("Próg &dolny", self.lower_spin)
        fields.addRow("Próg &górny", self.upper_spin)
        layout.addLayout(fields)

        self.validation = QLabel("Próg dolny musi być mniejszy lub równy progowi górnemu.")
        self.validation.setWordWrap(True)
        layout.addWidget(self.validation)

        buttons = QHBoxLayout()
        self.apply = QPushButton("Wykonaj - nowy obraz")
        self.apply.clicked.connect(self._submit)
        buttons.addWidget(self.apply)
        close = QPushButton("Zamknij")
        close.clicked.connect(self.close)
        buttons.addWidget(close)
        layout.addLayout(buttons)

        self.lower_spin.valueChanged.connect(self._refresh)
        self.upper_spin.valueChanged.connect(self._refresh)
        self._refresh()
        self.lower_spin.setFocus()

    def _refresh(self) -> None:
        lower = self.lower_spin.value()
        upper = self.upper_spin.value()
        valid = lower <= upper
        self.plot.set_threshold_range(lower, upper)
        self.validation.setVisible(not valid)
        self.apply.setEnabled(valid)

    def _submit(self) -> None:
        self.requested.emit(self.document_id, self.lower_spin.value(), self.upper_spin.value())
