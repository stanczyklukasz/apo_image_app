"""Samodzielne algorytmy punktowe na monochromatycznych obrazach uint8.

Przetwarzanie każdego piksela oraz budowa LUT są jawne. Moduł świadomie
nie importuje OpenCV, NumPy stosowany jest tylko jako kontener obrazu.
"""

import numpy as np
from numpy.typing import NDArray

from apo.algorithms.histogram import count_histogram


def _validate(pixels: NDArray[np.uint8]) -> None:
    if pixels.dtype != np.uint8 or pixels.ndim != 2 or not all(pixels.shape):
        raise ValueError("Operacja wymaga niepustego, 8-bitowego obrazu w odcieniach szarości.")


def _apply_lut(pixels: NDArray[np.uint8], mapping: list[int]) -> NDArray[np.uint8]:
    _validate(pixels)
    if len(mapping) != 256 or any(not (0 <= v <= 255) for v in mapping):
        raise ValueError("Tablica przekodowania musi zawierać 256 wartości 0-255.")
    output = np.empty_like(pixels)
    height, width = pixels.shape
    for y in range(height):
        for x in range(width):
            output[y, x] = mapping[int(pixels[y, x])]
    return output


def apply_mapping(pixels: NDArray[np.uint8], mapping: list[int]) -> NDArray[np.uint8]:
    """Zastosuj podaną tablicę LUT jako operację punktową, zwróć nowy obraz."""
    return _apply_lut(pixels, mapping)


def negate(pixels: NDArray[np.uint8]) -> NDArray[np.uint8]:
    return _apply_lut(pixels, [255 - level for level in range(256)])


def requantize(pixels: NDArray[np.uint8], levels: int) -> NDArray[np.uint8]:
    """Kwantyzacja do 2..256 równych przedziałów, wyjście w całym zakresie uint8."""
    if not isinstance(levels, int) or not 2 <= levels <= 256:
        raise ValueError("Liczba poziomów kwantyzacji musi należeć do przedziału 2-256.")
    # indeks przedziału przez jawne dzielenie; 255 trafia do ostatniego.
    table = []
    for level in range(256):
        bucket = min(level * levels // 256, levels - 1)
        table.append(round(bucket * 255 / (levels - 1)))
    return _apply_lut(pixels, table)


def threshold_binary(pixels: NDArray[np.uint8], threshold: int) -> NDArray[np.uint8]:
    _check_threshold(threshold)
    return _apply_lut(pixels, [0 if level <= threshold else 255 for level in range(256)])


def threshold_inverse_gray(pixels: NDArray[np.uint8], threshold: int) -> NDArray[np.uint8]:
    """Zatwierdzona decyzja DEC-02: p<=t zachowaj p, p>t ustaw 0."""
    _check_threshold(threshold)
    return _apply_lut(pixels, [level if level <= threshold else 0 for level in range(256)])


def threshold_range(pixels: NDArray[np.uint8], lower: int, upper: int) -> NDArray[np.uint8]:
    """Zwróć maskę 0/255 dla domkniętego przedziału jasności LAB3."""
    _check_threshold(lower)
    _check_threshold(upper)
    if lower > upper:
        raise ValueError("Próg dolny musi być mniejszy lub równy progowi górnemu.")

    mapping = []
    for level in range(256):
        in_range = lower <= level <= upper
        mapping.append(255 if in_range else 0)
    return _apply_lut(pixels, mapping)


def _check_threshold(value: int) -> None:
    if not isinstance(value, int) or not 0 <= value <= 255:
        raise ValueError("Próg musi być liczbą całkowitą w zakresie 0-255.")


def stretch_linear(
    pixels: NDArray[np.uint8],
    source_min: int | None = None,
    source_max: int | None = None,
    target_min: int = 0,
    target_max: int = 255,
) -> NDArray[np.uint8]:
    """Liniowe rozciąganie [p1,p2]→[q3,q4] z nasyceniem poza [p1,p2].

    Przy braku p1/p2 wybierany jest najmniejszy i największy zajęty poziom.
    Obraz o stałej jasności pozostaje niezmieniony, by uniknąć dzielenia przez zero.
    """
    _validate(pixels)
    counts = count_histogram(pixels)
    occupied = [i for i in range(256) if counts[i, 0] > 0]
    p_min = occupied[0] if source_min is None else source_min
    p_max = occupied[-1] if source_max is None else source_max
    if not all(isinstance(v, int) and 0 <= v <= 255 for v in (p_min, p_max, target_min, target_max)):
        raise ValueError("Granice muszą należeć do zakresu 0-255.")
    if p_min > p_max or target_min >= target_max:
        raise ValueError("Dolne granice zakresów muszą być mniejsze od górnych.")
    if p_min == p_max:
        if len(occupied) == 1:
            return pixels.copy()
        raise ValueError("Nie można rozciągnąć zakresu o zerowej szerokości.")
    mapping = []
    for level in range(256):
        if level <= p_min:
            output_level = target_min
        elif level >= p_max:
            output_level = target_max
        else:
            output_level = round(target_min + (level - p_min) * (target_max - target_min) / (p_max - p_min))
        mapping.append(output_level)
    return _apply_lut(pixels, mapping)


def equalize_selective(pixels: NDArray[np.uint8]) -> NDArray[np.uint8]:
    """Selektywna equalizacja wg W1: CDF, D0, LUT'=(D-D0)/(1-D0)*255.

    Na podstawie histogramu budowana jest nowa tablica przekodowań,
    której użycie celowo zachowuje selektywny (nierówny) rozkład wyjścia.
    """
    _validate(pixels)
    counts = count_histogram(pixels)
    total = pixels.shape[0] * pixels.shape[1]
    cumulative = 0
    first_nonzero = None
    mapping = []
    for level in range(256):
        cumulative += int(counts[level, 0])
        if first_nonzero is None and cumulative:
            first_nonzero = cumulative
        if first_nonzero is None or total == first_nonzero:
            mapped = level  # stały obraz, brak zdefiniowanego mianownika
        else:
            mapped = round((cumulative - first_nonzero) * 255 / (total - first_nonzero))
        mapping.append(max(0, min(255, mapped)))
    return _apply_lut(pixels, mapping)
