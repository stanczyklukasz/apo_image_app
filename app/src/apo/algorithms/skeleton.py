"""Ręczne pocienianie maski binarnej metodą Zhanga-Suena."""

import numpy as np
from numpy.typing import NDArray

_CARDINAL_OFFSETS = ((-1, 0), (0, 1), (1, 0), (0, -1))


def skeletonize(pixels: NDArray[np.uint8]) -> NDArray[np.uint8]:
    """Zwróć szkielet w kodowaniu wejścia, 0/1 albo 0/255."""
    error = "Szkieletyzacja wymaga maski 0/1 lub 0/255. Najpierw wykonaj progowanie."
    if not isinstance(pixels, np.ndarray) or pixels.ndim != 2 or pixels.dtype != np.uint8:
        raise ValueError(error)
    if not pixels.size:
        raise ValueError(error)

    height, width = pixels.shape
    mask = [bytearray(width + 2) for _ in range(height + 2)]
    foreground = 0
    for y, row in enumerate(pixels, start=1):
        for x, pixel in enumerate(row, start=1):
            level = int(pixel)
            if level == 0:
                continue
            if level not in (1, 255) or (foreground and level != foreground):
                raise ValueError(error)
            foreground = level
            mask[y][x] = 1

    # Kandydat ma jeden ciąg tła długości co najmniej 2 wokół siebie,
    # więc przynajmniej jeden z sąsiadów N/E/S/W jest tłem.
    boundary = {
        (y, x)
        for y in range(1, height + 1)
        for x in range(1, width + 1)
        if mask[y][x] and any(mask[y + dy][x + dx] == 0 for dy, dx in _CARDINAL_OFFSETS)
    }

    while True:
        first_changed = _thin_phase(mask, boundary, first=True)
        second_changed = _thin_phase(mask, boundary, first=False)
        if not (first_changed or second_changed):
            break

    result = np.array([row[1:-1] for row in mask[1:-1]], dtype=np.uint8)
    return result * foreground


def _thin_phase(mask: list[bytearray], boundary: set[tuple[int, int]], *, first: bool) -> bool:
    to_remove = []
    for y, x in boundary:
        above, current, below = mask[y - 1], mask[y], mask[y + 1]
        north, east, south, west = above[x], current[x + 1], below[x], current[x - 1]
        south_east = below[x + 1]
        neighbors = (north, above[x + 1], east, south_east, south, below[x - 1], west, above[x - 1])
        neighbor_count = sum(neighbors)
        if not 2 <= neighbor_count <= 6:
            continue
        transitions = sum(
            before == 0 and after == 1
            for before, after in zip(neighbors, neighbors[1:] + neighbors[:1], strict=True)
        )
        if transitions != 1:
            continue

        if first:
            blocked = (north and east and south) or (east and south and west)
        else:
            blocked = (north and east and west) or (north and south and west)
        if blocked:
            continue

        if east and south_east and south and _is_isolated_square(mask, y, x):
            # Zachowaj lewy górny piksel izolowanego bloku 2x2.
            continue
        to_remove.append((y, x))

    # Każda decyzja w tej fazie korzysta z tego samego stanu maski.
    for y, x in to_remove:
        mask[y][x] = 0
    boundary.difference_update(to_remove)
    for y, x in to_remove:
        for dy, dx in _CARDINAL_OFFSETS:
            if mask[y + dy][x + dx]:
                boundary.add((y + dy, x + dx))
    return bool(to_remove)


def _is_isolated_square(mask: list[bytearray], y: int, x: int) -> bool:
    """Sprawdź, czy pełny blok 2x2 jest otoczony tłem."""
    for row in range(y - 1, y + 3):
        for column in range(x - 1, x + 3):
            inside = y <= row <= y + 1 and x <= column <= x + 1
            if not inside and mask[row][column]:
                return False
    return True
