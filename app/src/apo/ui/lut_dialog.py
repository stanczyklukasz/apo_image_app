import numpy as np
from numpy.typing import NDArray
from PySide6.QtWidgets import (
    QAbstractItemView,
    QDialog,
    QDialogButtonBox,
    QHeaderView,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from apo.domain.image_document import ImageDocument


class LutDialog(QDialog):
    def __init__(
        self, document: ImageDocument, counts: NDArray[np.int64], parent: QWidget | None = None
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle(f"Tablica LUT - {document.name}")
        self.resize(540, 520)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(f"Liczba pikseli: {document.width * document.height}", self))
        layout.addWidget(QLabel("Tablica liczników histogramu dla poziomów 0–255.", self))
        if document.pixels.ndim == 3 and document.pixels.shape[2] == 4:
            note = QLabel("Zliczane są wszystkie piksele RGB; kanał alfa jest pomijany.", self)
            note.setWordWrap(True)
            layout.addWidget(note)

        headers = (
            ["Poziom", "Liczba pikseli"] if counts.shape[1] == 1 else ["Poziom", "R", "G", "B"]
        )
        table = QTableWidget(256, len(headers), self)
        table.setHorizontalHeaderLabels(headers)
        table.verticalHeader().hide()
        table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        for intensity in range(256):
            table.setItem(intensity, 0, QTableWidgetItem(str(intensity)))
            for channel in range(counts.shape[1]):
                table.setItem(
                    intensity, channel + 1, QTableWidgetItem(str(counts[intensity, channel]))
                )
        layout.addWidget(table)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close, self)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
