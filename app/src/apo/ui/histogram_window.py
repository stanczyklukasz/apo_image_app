"""Niemodalny histogram LAB1 z ręcznym QPainter i progowaniem w jego kontekście."""

from uuid import UUID

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QComboBox, QDialog, QHBoxLayout, QLabel, QPushButton, QSlider, QSpinBox,
    QVBoxLayout,
)

from apo.algorithms.histogram_stats import histogram_stats
from apo.domain.image_document import ImageDocument
from apo.ui.histogram_plot import HistogramPlot


class HistogramWindow(QDialog):
    threshold_requested = Signal(object, str, int)  # dokument, nazwa algorytmu, próg

    def __init__(self, document: ImageDocument, counts: NDArray[np.int64]) -> None:
        super().__init__(None)
        self.document_id: UUID = document.document_id
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.setWindowTitle(f"Histogram i progowanie — {document.name}")
        self.resize(620, 440)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(f"Dokument: {document.name}  |  {document.width} × {document.height} px"))
        layout.addWidget(QLabel("Histogram słupkowy: ręczne liczenie, normowanie i rysowanie QPainter."))
        channels = ["Szarości"] if counts.shape[1] == 1 else ["R — czerwony", "G — zielony", "B — niebieski"]
        row = QHBoxLayout()
        row.addWidget(QLabel("Kanał:"))
        self.channel = QComboBox()
        self.channel.addItems(channels)
        row.addWidget(self.channel)
        row.addStretch()
        layout.addLayout(row)
        self.plot = HistogramPlot()
        self.plot.setMinimumHeight(230)
        layout.addWidget(self.plot)
        self.stats_label = QLabel()
        self.stats_label.setWordWrap(True)
        layout.addWidget(self.stats_label)
        line = QHBoxLayout()
        line.addWidget(QLabel("Próg:"))
        self.threshold_slider = QSlider(Qt.Orientation.Horizontal)
        self.threshold_slider.setRange(0, 255)
        self.threshold_slider.setValue(128)
        line.addWidget(self.threshold_slider)
        self.threshold_spin = QSpinBox()
        self.threshold_spin.setRange(0, 255)
        self.threshold_spin.setValue(128)
        line.addWidget(self.threshold_spin)
        layout.addLayout(line)
        actions = QHBoxLayout()
        self.binary_button = QPushButton("Progowanie binarne → nowy obraz")
        self.inverse_button = QPushButton("Odwrotne z zachowaniem szarości → nowy obraz")
        self.binary_button.setEnabled(document.pixels.ndim == 2)
        self.inverse_button.setEnabled(document.pixels.ndim == 2)
        actions.addWidget(self.binary_button)
        actions.addWidget(self.inverse_button)
        layout.addLayout(actions)
        if document.pixels.ndim != 2:
            layout.addWidget(QLabel("Progowanie LAB 1 wymaga obrazu w skali szarości."))
        close = QPushButton("Zamknij")
        close.clicked.connect(self.close)
        layout.addWidget(close, 0, Qt.AlignmentFlag.AlignRight)
        self._counts = counts.copy()
        self.channel.currentIndexChanged.connect(self._refresh)
        self.threshold_slider.valueChanged.connect(self.threshold_spin.setValue)
        self.threshold_spin.valueChanged.connect(self.threshold_slider.setValue)
        self.threshold_spin.valueChanged.connect(self.plot.set_threshold)
        self.binary_button.clicked.connect(lambda: self.threshold_requested.emit(self.document_id, "binary", self.threshold_spin.value()))
        self.inverse_button.clicked.connect(lambda: self.threshold_requested.emit(self.document_id, "inverse", self.threshold_spin.value()))
        self._refresh()

    def _refresh(self, unused: int = 0) -> None:
        del unused
        idx = max(0, self.channel.currentIndex())
        vals = self._counts[:, idx]
        colors = ["#9da9bb"] if self._counts.shape[1] == 1 else ["#ee7474", "#6fcba3", "#76aefa"]
        self.plot.set_counts(vals, colors[idx])
        self.plot.set_threshold(self.threshold_spin.value())
        s = histogram_stats(vals)
        self.stats_label.setText(
            f"Piksele: {s.count}  |  średnia: {s.mean:.2f}  |  mediana: {s.median:.2f}  |  "
            f"odch. std.: {s.stddev:.2f}  |  min: {s.minimum}  |  max: {s.maximum}"
        )
