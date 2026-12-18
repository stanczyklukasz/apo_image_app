"""Progowanie obrazów w odcieniach szarości dla LAB3."""

from typing import cast

import cv2
import numpy as np
from numpy.typing import NDArray


def _validate_gray(pixels: NDArray[np.uint8]) -> None:
    if pixels.dtype != np.uint8 or pixels.ndim != 2 or not pixels.size:
        raise ValueError("Operacja wymaga niepustego, 8-bitowego obrazu w odcieniach szarości.")


def threshold_range(pixels: NDArray[np.uint8], lower: int, upper: int) -> NDArray[np.uint8]:
    """Zwróć maskę 0/255 dla domkniętego przedziału jasności."""
    if not all(isinstance(bound, int) and 0 <= bound <= 255 for bound in (lower, upper)):
        raise ValueError("Próg musi być liczbą całkowitą w zakresie 0-255.")
    if lower > upper:
        raise ValueError("Próg dolny musi być mniejszy lub równy progowi górnemu.")
    _validate_gray(pixels)

    return cast(NDArray[np.uint8], cv2.inRange(pixels, int(lower), int(upper)))


def threshold_otsu(pixels: NDArray[np.uint8]) -> tuple[int, NDArray[np.uint8]]:
    """Zwróć próg Otsu i maskę 0/255."""
    _validate_gray(pixels)
    lowest, highest, _, _ = cv2.minMaxLoc(pixels)
    if lowest == highest:
        return int(lowest), np.zeros_like(pixels)

    threshold, mask = cv2.threshold(pixels, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)
    return int(threshold), cast(NDArray[np.uint8], mask)
