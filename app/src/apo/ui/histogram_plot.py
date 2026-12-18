"""Ręczne słupki histogramu: własna normalizacja i 256 wywołań QPainter.

Nie używamy chart series, automatycznych wykresów słupkowych ani OpenCV.
"""

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QPainter, QPaintEvent, QPen
from PySide6.QtWidgets import QWidget


class HistogramPlot(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._values = np.zeros(256, dtype=np.int64)
        self._color = QColor("#84b9ff")
        self._thresholds: tuple[int, ...] = ()
        self.setMinimumSize(300, 155)

    def set_counts(self, values: NDArray[np.int64], color: str = "#84b9ff") -> None:
        if values.shape != (256,) or np.any(values < 0):
            raise ValueError("Wykres wymaga 256 nieujemnych liczników.")
        self._values = values.copy()
        self._color = QColor(color)
        self.update()

    def set_threshold(self, threshold: int | None) -> None:
        self._thresholds = () if threshold is None else (threshold,)
        self.update()

    def set_threshold_range(self, lower: int, upper: int) -> None:
        self._thresholds = (lower, upper) if lower <= upper else ()
        self.update()

    def paintEvent(self, event: QPaintEvent) -> None:
        del event
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, False)
        painter.fillRect(self.rect(), QColor("#1d2330"))
        left, right, top, bottom = 37, 13, 13, 24
        width = max(1, self.width() - left - right)
        height = max(1, self.height() - top - bottom)
        base_y = top + height
        painter.setPen(QPen(QColor("#77859a"), 1))
        painter.drawLine(left, base_y, left + width, base_y)
        painter.drawLine(left, top, left, base_y)
        painter.setPen(QColor("#cdd6e3"))
        painter.drawText(left - 2, self.height() - 5, "0")
        painter.drawText(left + width - 19, self.height() - 5, "255")
        max_count = 0
        for intensity in range(256):
            max_count = max(max_count, int(self._values[intensity]))
        if max_count > 0:
            painter.drawText(2, top + 10, str(max_count))
            painter.setPen(QPen(self._color, 1))
            painter.setBrush(self._color)
            for intensity in range(256):
                # Jednoznaczne normowanie wysokości i własnoręczny słupek.
                h = int(self._values[intensity]) * height / max_count
                x0 = left + intensity * width / 256
                x1 = left + (intensity + 1) * width / 256
                if h > 0:
                    painter.drawRect(QRectF(x0, base_y - h, max(0.1, x1 - x0), h))
        if len(self._thresholds) == 1:
            (threshold,) = self._thresholds
            x = left + (threshold + 0.5) * width / 256
            painter.setPen(QPen(QColor("#ffbf69"), 2, Qt.PenStyle.DashLine))
            painter.drawLine(round(x), top, round(x), base_y)
            painter.setPen(QColor("#ffcf8e"))
            label_x = max(left, min(round(x) - 4, left + width - 22))
            painter.drawText(label_x, top + 12, str(threshold))
        elif self._thresholds:
            lower, upper = self._thresholds
            start = left + lower * width / 256
            end = left + (upper + 1) * width / 256
            painter.fillRect(QRectF(start, top, end - start, height), QColor(255, 191, 105, 35))
            painter.setPen(QPen(QColor("#ffbf69"), 2, Qt.PenStyle.DashLine))
            painter.drawLine(round(start), top, round(start), base_y)
            painter.drawLine(round(end), top, round(end), base_y)
        painter.end()
