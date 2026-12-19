"""Etykietowanie spójnych obszarów maski binarnej."""

from dataclasses import dataclass
from typing import cast

import cv2
import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True, slots=True)
class BinaryComponents:
    labels: NDArray[np.int32]
    stats: NDArray[np.int32]

    @property
    def count(self) -> int:
        return self.stats.shape[0] - 1

    def mask(self, label: int | None = None) -> NDArray[np.uint8]:
        """Zwróć maskę 0/1 jednej składowej albo całości."""
        if label is None:
            return (self.labels != 0).astype(np.uint8)
        if not 1 <= label <= self.count:
            raise ValueError("Wybrana składowa nie istnieje.")
        return (self.labels == label).astype(np.uint8)

    def pixel_count(self, label: int | None = None) -> int:
        if label is None:
            return self.labels.size - int(self.stats[0, cv2.CC_STAT_AREA])
        if not 1 <= label <= self.count:
            raise ValueError("Wybrana składowa nie istnieje.")
        return int(self.stats[label, cv2.CC_STAT_AREA])


def label_binary_components(
    pixels: NDArray[np.uint8], *, dark_foreground: bool = False
) -> BinaryComponents:
    """Oznacz składowe 8-spójne. Etykieta 0 oznacza tło."""
    error = "Wymagana jest maska binarna 0/1 lub 0/255. Najpierw wykonaj segmentację."
    if not isinstance(pixels, np.ndarray) or pixels.ndim != 2 or pixels.dtype != np.uint8:
        raise ValueError(error)
    if not pixels.size:
        raise ValueError(error)
    high = int(pixels.max())
    if high not in (0, 1, 255) or not np.all((pixels == 0) | (pixels == high)):
        raise ValueError(error)

    foreground = pixels == 0 if dark_foreground else pixels != 0
    _, labels, stats, _ = cv2.connectedComponentsWithStats(
        foreground.astype(np.uint8), connectivity=8, ltype=cv2.CV_32S
    )
    return BinaryComponents(cast(NDArray[np.int32], labels), cast(NDArray[np.int32], stats))
