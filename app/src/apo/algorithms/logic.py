"""LAB 2 / zadanie 2: logiczne operacje na bitach odpowiadających sobie pikseli."""

import numpy as np
from numpy.typing import NDArray

from apo.algorithms.arithmetic import _compatible, _gray


def bitwise_not(image: NDArray[np.uint8]) -> NDArray[np.uint8]:
    image = _gray(image)
    result = np.empty_like(image)
    for y in range(image.shape[0]):
        for x in range(image.shape[1]):
            result[y, x] = (~int(image[y, x])) & 255
    return result


def bitwise_pair(first: NDArray[np.uint8], second: NDArray[np.uint8], operator: str) -> NDArray[np.uint8]:
    first, second = _compatible((first, second), 2, 2)
    if operator not in ("and", "or", "xor"):
        raise ValueError("Nieznana operacja logiczna. Dostępne: AND, OR, XOR.")
    result = np.empty_like(first)
    for y in range(first.shape[0]):
        for x in range(first.shape[1]):
            a, b = int(first[y, x]), int(second[y, x])
            if operator == "and":
                result[y, x] = a & b
            elif operator == "or":
                result[y, x] = a | b
            else:
                result[y, x] = a ^ b
    return result


def mask_to_8bit(image: NDArray[np.uint8]) -> NDArray[np.uint8]:
    """0/1 -> 0/255; odrzuca wartości spoza zapisu maski binarnej."""
    image = _gray(image)
    if not np.all((image == 0) | (image == 1)):
        raise ValueError("Maska wejściowa musi zawierać tylko 0 i 1.")
    return (image * 255).astype(np.uint8)


def mask_to_binary(image: NDArray[np.uint8]) -> NDArray[np.uint8]:
    """0/255 -> 0/1, aby móc przeprowadzać właściwe operacje na bitach."""
    image = _gray(image)
    if not np.all((image == 0) | (image == 255)):
        raise ValueError("Maska wejściowa musi zawierać tylko 0 i 255.")
    return (image // 255).astype(np.uint8)
