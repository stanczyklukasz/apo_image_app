"""Obliczenia obrazu w tle, bez blokowania wątku GUI.

QThreadPool wpływa na responsywność, nie gwarantuje przyspieszenia Pythona.
"""

from collections.abc import Callable
from dataclasses import dataclass
from uuid import UUID, uuid4

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import QObject, QRunnable, Signal

from apo.algorithms.grabcut import GrabCutResult


@dataclass(frozen=True, slots=True)
class LabeledImageResult:
    label: str
    pixels: NDArray[np.uint8]


type ImageAlgorithm = Callable[
    [NDArray[np.uint8]], NDArray[np.uint8] | LabeledImageResult | GrabCutResult
]


class OperationSignals(QObject):
    completed = Signal(object)  # (token, source UUID, label, pixels or GrabCutResult)
    failed = Signal(object)  # (token, error description)


class ImageOperationJob(QRunnable):
    def __init__(
        self,
        source_id: UUID,
        label: str,
        pixels: NDArray[np.uint8],
        algorithm: ImageAlgorithm,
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
            if isinstance(result, LabeledImageResult):
                label, pixels = result.label, result.pixels
            else:
                label, pixels = self.label, result
            self.signals.completed.emit((self.token, self.source_id, label, pixels))
        except Exception as error:
            self.signals.failed.emit((self.token, str(error)))
