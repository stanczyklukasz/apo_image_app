"""Niezależne, niemodalne okno histogramu jednego kanału RGB / RGBA.

Słupki rysuje wspólny HistogramPlot metodą QPainter (bez generatora wykresów).
Nie zawiera progowania; istniejące narzędzie progowania dla szarości pozostaje bez zmian.
"""

from uuid import UUID

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog, QLabel, QPushButton, QVBoxLayout

from apo.algorithms.histogram_stats import histogram_stats
from apo.domain.image_document import ImageDocument
from apo.ui.histogram_plot import HistogramPlot


CHANNELS = (
    ("R", "czerwony", "#ee7474"),
    ("G", "zielony", "#6fcba3"),
    ("B", "niebieski", "#76aefa"),
    ("A", "alfa", "#b3b6d7"),
)


class ChannelHistogramWindow(QDialog):
    """Jedno okno systemowe na kanał, z przypisanym identyfikatorem dokumentu."""

    def __init__(
        self, document: ImageDocument, counts: NDArray[np.int64], channel_index: int
    ) -> None:
        super().__init__(None)
        if counts.shape != (256,):
            raise ValueError("Histogram kanału musi mieć 256 poziomów.")
        if not 0 <= channel_index < len(CHANNELS):
            raise ValueError("Nieznany kanał histogramu.")
        self.document_id: UUID = document.document_id
        self.channel_index = channel_index
        self.channel_name, long_name, color = CHANNELS[channel_index]
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.setWindowTitle(f"Histogram {self.channel_name} ({long_name}) — {document.name}")
        self.resize(465, 355)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(f"{document.name}  |  {document.width} × {document.height} px"))
        layout.addWidget(QLabel(f"Kanał: {self.channel_name} — {long_name}"))
        self.plot = HistogramPlot(self)
        self.plot.setMinimumHeight(210)
        self.plot.set_counts(counts, color)
        layout.addWidget(self.plot)
        stat = histogram_stats(counts)
        self.stats_label = QLabel(
            f"Piksele: {stat.count}  |  średnia: {stat.mean:.2f}  |  "
            f"mediana: {stat.median:.2f}  |  "
            f"odch. std.: {stat.stddev:.2f}  |  min: {stat.minimum}  |  max: {stat.maximum}"
        )
        self.stats_label.setWordWrap(True)
        layout.addWidget(self.stats_label)
        close = QPushButton("Zamknij")
        close.clicked.connect(self.close)
        layout.addWidget(close, 0, Qt.AlignmentFlag.AlignRight)
