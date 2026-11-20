"""Obliczenia obrazu w tle, bez blokowania wątku GUI.

QThreadPool wpływa na responsywność, nie gwarantuje przyspieszenia Pythona.
"""

from collections.abc import Callable
from uuid import UUID, uuid4

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import QObject, QRunnable, Signal


class OperationSignals(QObject):
    completed = Signal(object)  # (token, source UUID, label, pixels)
    failed = Signal(object)  # (token, error description)


class ImageOperationJob(QRunnable):
    def __init__(
        self,
        source_id: UUID,
        label: str,
        pixels: NDArray[np.uint8],
        algorithm: Callable[[NDArray[np.uint8]], NDArray[np.uint8]],
    ) -> None:
        super().__init__()
        self.setAutoDelete(False)
        self.token = uuid4()
        self.source_id = source_id
        self.label = label
        self.pixels = pixels.copy()
        self.algorithm = algorithm
        self.signals = OperationSignals()

    def run(self) -> None:
        try:
            result = self.algorithm(self.pixels)
            self.signals.completed.emit((self.token, self.source_id, self.label, result))
        except Exception as error:
            self.signals.failed.emit((self.token, str(error)))
