"""Progowanie obrazów w odcieniach szarości dla LAB3."""

from math import isfinite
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


def threshold_adaptive(
    pixels: NDArray[np.uint8],
    method: str,
    block_size: int,
    c: float,
    *,
    inverse: bool = False,
) -> NDArray[np.uint8]:
    """Zwróć maskę 0/255, odejmując C od lokalnej średniej."""
    _validate_gray(pixels)
    adaptive_method = {
        "mean": cv2.ADAPTIVE_THRESH_MEAN_C,
        "gaussian": cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    }.get(method)
    if adaptive_method is None:
        raise ValueError("Nieznana metoda progowania adaptacyjnego.")
    if not isinstance(block_size, int) or block_size < 3 or block_size % 2 == 0:
        raise ValueError("Rozmiar okna musi być nieparzysty i wynosić co najmniej 3.")
    if not isfinite(c):
        raise ValueError("Parametr C musi być liczbą skończoną.")

    threshold_type = cv2.THRESH_BINARY_INV if inverse else cv2.THRESH_BINARY
    # Poza tym zakresem wszystkie piksele już należą do jednej klasy.
    offset = max(-256.0, min(c, 256.0))
    mask = cv2.adaptiveThreshold(pixels, 255, adaptive_method, threshold_type, block_size, offset)
    return cast(NDArray[np.uint8], mask)
