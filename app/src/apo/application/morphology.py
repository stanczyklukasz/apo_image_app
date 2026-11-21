"""Wybór operacji LAB3; obliczenia są wydzielone do algorithms.morphology."""

import numpy as np
from numpy.typing import NDArray

from apo.algorithms.morphology import closing, dilate, erode, opening


def apply_morphology(
    pixels: NDArray[np.uint8], *, operation: str, element: str
) -> NDArray[np.uint8]:
    algorithms = {"erode": erode, "dilate": dilate, "opening": opening, "closing": closing}
    if operation not in algorithms:
        raise ValueError("Nieznana operacja morfologiczna.")
    return algorithms[operation](pixels, element)
