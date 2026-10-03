import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel, QScrollArea, QWidget

from apo.ui.image_adapter import to_qimage


class ImageView(QScrollArea):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._label = QLabel("Otwórz obraz przez Plik → Otwórz…")
        self._label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setWidget(self._label)

    def set_image(self, pixels: NDArray[np.uint8]) -> None:
        self._label.setPixmap(QPixmap.fromImage(to_qimage(pixels)))
        self._label.adjustSize()
