"""Ręczne zliczanie pikseli do histogramu / tablicy LUT (LAB 1).

Domyślnie zachowujemy historyczny kontrakt LUT dla RGBA (kolumny RGB).
Histogramy obrazów RGBA mogą dodatkowo zażądać kolumny alfa.
"""

import numpy as np
from numpy.typing import NDArray


def count_histogram(
    pixels: NDArray[np.uint8], *, include_alpha: bool = False
) -> NDArray[np.int64]:
    """Policz liczności poziomów 0-255 ręcznie, bez algorytmów OpenCV/NumPy hist.

    Wynik ma postać ``counts[poziom, kanał]``. Dla RGBA ``include_alpha=False``
    utrzymuje trzy kolumny wykorzystywane w niezmienionym oknie LUT.
    """
    if pixels.dtype != np.uint8:
        raise ValueError("Tablica LUT obsługuje obrazy uint8 (poziomy 0-255).")

    if pixels.ndim != 2 and not (pixels.ndim == 3 and pixels.shape[2] in (3, 4)):
        raise ValueError("Oczekiwano obrazu w szarości, RGB lub RGBA.")

    height, width = pixels.shape[:2]
    if height == 0 or width == 0:
        raise ValueError("Nie można policzyć tablicy LUT pustego obrazu.")

    channel_count = 1 if pixels.ndim == 2 else 4 if include_alpha and pixels.shape[2] == 4 else 3
    counts = np.zeros((256, channel_count), dtype=np.int64)

    for y in range(height):
        for x in range(width):
            if channel_count == 1:
                intensity = int(pixels[y, x])
                counts[intensity, 0] += 1
            else:
                for channel in range(channel_count):
                    intensity = int(pixels[y, x, channel])
                    counts[intensity, channel] += 1

    return counts
