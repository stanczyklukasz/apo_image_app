"""LAB 2 / zadanie 1: własne algorytmy arytmetyczne, BEZ OpenCV.

Wszystkie operacje pracują na 8-bitowych obrazach monochromatycznych.
Przy braku wysycenia uprzednio zawężamy zakres operandów, zgodnie z PDF.
"""

from collections.abc import Sequence

import numpy as np
from numpy.typing import NDArray


def _gray(pixels: NDArray[np.uint8]) -> NDArray[np.uint8]:
    if (
        not isinstance(pixels, np.ndarray)
        or pixels.dtype != np.uint8
        or pixels.ndim != 2
        or not pixels.size
    ):
        raise ValueError("Wymagany jest niepusty, jednokanałowy obraz uint8 (skala szarości).")
    return pixels


def _compatible(
    images: Sequence[NDArray[np.uint8]], min_count: int, max_count: int
) -> list[NDArray[np.uint8]]:
    if not min_count <= len(images) <= max_count:
        raise ValueError(f"Wybierz od {min_count} do {max_count} obrazów wejściowych.")
    verified = [_gray(image) for image in images]
    shape = verified[0].shape
    if any(image.shape != shape for image in verified[1:]):
        raise ValueError("Obrazy wejściowe muszą mieć identyczną szerokość i wysokość.")
    return verified


def add_images(
    images: Sequence[NDArray[np.uint8]], *, saturation: bool = True
) -> NDArray[np.uint8]:
    """Dodaje od 2 do 5 obrazów. Brak wysycenia = wstępne zawężenie do 0..floor(255/N)."""
    verified = _compatible(images, 2, 5)
    n = len(verified)
    result = np.zeros(verified[0].shape, dtype=np.int64)
    upper = 255 // n
    for image in verified:
        for y in range(image.shape[0]):
            for x in range(image.shape[1]):
                value = int(image[y, x])
                if not saturation:
                    # Osobne zwężenie każdego operandu, bez ukrytego uint8 overflow.
                    value = value * upper // 255
                result[y, x] += value
    return np.clip(result, 0, 255).astype(np.uint8)


def add_constant(
    image: NDArray[np.uint8], constant: int, *, saturation: bool = True
) -> NDArray[np.uint8]:
    """Dodanie stałej; wariant bez wysycenia najpierw zawęża zakres obrazu."""
    image = _gray(image)
    value = int(constant)
    if not saturation and abs(value) > 255:
        raise ValueError("Bez wysycenia: stała musi być w zakresie -255..255.")
    result = np.empty_like(image)
    low, high = max(0, -value), min(255, 255 - value)
    for y in range(image.shape[0]):
        for x in range(image.shape[1]):
            before = int(image[y, x])
            if not saturation:
                before = min(max(before, low), high)
            result[y, x] = min(255, max(0, before + value))
    return result


def multiply_constant(
    image: NDArray[np.uint8], constant: int, *, saturation: bool = True
) -> NDArray[np.uint8]:
    """Mnożenie przez liczbę całkowitą, ze świadomą polityką wartości ujemnych."""
    image = _gray(image)
    value = int(constant)
    if not saturation and value < 0:
        raise ValueError("Bez wysycenia mnożnik musi być nieujemny (wynik to uint8).")
    result = np.empty_like(image)
    max_input = 255 if value == 0 else 255 // value if value > 0 else 0
    for y in range(image.shape[0]):
        for x in range(image.shape[1]):
            before = int(image[y, x])
            if not saturation:
                before = min(before, max_input)
            result[y, x] = min(255, max(0, before * value))
    return result


def difference(
    first: NDArray[np.uint8],
    second: NDArray[np.uint8],
    *,
    absolute: bool = False,
    signed_view: bool = False,
) -> NDArray[np.uint8]:
    """Różnica A-B lub jej prezentacja w 8 bitach z zerem na poziomie 128."""
    if absolute and signed_view:
        raise ValueError("Wybierz moduł lub widok różnicy ze znakiem.")
    first, second = _compatible((first, second), 2, 2)
    result = np.empty_like(first)
    for y in range(first.shape[0]):
        for x in range(first.shape[1]):
            delta = int(first[y, x]) - int(second[y, x])
            if absolute:
                delta = abs(delta)
            elif signed_view:
                delta = (delta + 256) // 2
            result[y, x] = max(delta, 0)
    return result
