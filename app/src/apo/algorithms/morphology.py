"""LAB3 zadanie 3: ręczna morfologia szarości i masek binarnych uint8.

Element 5x5 ma punkt odniesienia (2, 2). Sąsiedzi poza obrazem są pomijani:
odpowiada to neutralnemu brzegowi 255 dla erozji i 0 dla dylacji.
Każda operacja zwraca nową tablicę o wymiarach i dtype źródła.
"""

import numpy as np
from numpy.typing import NDArray


def structuring_element(name: str) -> NDArray[np.uint8]:
    """Zbuduj jawnie krzyż lub prostokąt 5x5; 1 oznacza aktywne pole."""
    if name not in ("cross", "rectangle"):
        raise ValueError("Nieznany element strukturalny. Wybierz krzyż lub prostokąt.")
    mask = np.zeros((5, 5), dtype=np.uint8)
    for row in range(5):
        for column in range(5):
            if name == "rectangle" or row == 2 or column == 2:
                mask[row, column] = 1
    return mask


def _extrema(pixels: NDArray[np.uint8], element: str, *, erosion: bool) -> NDArray[np.uint8]:
    if (
        not isinstance(pixels, np.ndarray)
        or pixels.dtype != np.uint8
        or pixels.ndim != 2
        or not pixels.size
    ):
        raise ValueError("Wymagany jest niepusty obraz jednokanałowy uint8.")
    mask = structuring_element(element)
    offsets: list[tuple[int, int]] = []
    for row in range(5):
        for column in range(5):
            if mask[row, column] == 1:
                offsets.append((row - 2, column - 2))

    height, width = pixels.shape
    result = np.empty_like(pixels)
    for y in range(height):
        for x in range(width):
            extreme = 255 if erosion else 0
            for dy, dx in offsets:
                neighbor_y, neighbor_x = y + dy, x + dx
                if not (0 <= neighbor_y < height and 0 <= neighbor_x < width):
                    continue
                value = int(pixels[neighbor_y, neighbor_x])
                if erosion:
                    if value < extreme:
                        extreme = value
                elif value > extreme:
                    extreme = value
            result[y, x] = extreme
    return result


def erode(pixels: NDArray[np.uint8], element: str) -> NDArray[np.uint8]:
    """Minimum w aktywnym sąsiedztwie - dla maski pozostają wnętrza obiektów."""
    return _extrema(pixels, element, erosion=True)


def dilate(pixels: NDArray[np.uint8], element: str) -> NDArray[np.uint8]:
    """Maksimum w aktywnym sąsiedztwie - dla maski rozszerza obiekty."""
    return _extrema(pixels, element, erosion=False)


def opening(pixels: NDArray[np.uint8], element: str) -> NDArray[np.uint8]:
    """Otwarcie: erozja, następnie dylacja z tym samym elementem."""
    eroded = erode(pixels, element)
    return dilate(eroded, element)


def closing(pixels: NDArray[np.uint8], element: str) -> NDArray[np.uint8]:
    """Zamknięcie: dylacja, następnie erozja z tym samym elementem."""
    dilated = dilate(pixels, element)
    return erode(dilated, element)
