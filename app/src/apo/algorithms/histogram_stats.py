"""Statystyki ręcznie policzone z liczników histogramu LAB 1.

Brak np.histogram/calcHist; zarówno wartości, jak i liczności są jawnie
przetwarzane. Statystyki odnoszą się do jednego wskazanego kanału.
"""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True, slots=True)
class HistogramStats:
    count: int
    mean: float
    median: float
    stddev: float
    minimum: int | None
    maximum: int | None


def histogram_stats(counts: NDArray[np.int64]) -> HistogramStats:
    """Oblicz statystyki jednego kanału z 256 ręcznie zliczonych liczności."""
    if counts.shape != (256,) or not np.issubdtype(counts.dtype, np.integer):
        raise ValueError("Oczekiwano 256 całkowitych liczników jednego kanału.")
    n = 0
    weighted_sum = 0
    minimum = None
    maximum = None
    for level in range(256):
        amount = int(counts[level])
        if amount < 0:
            raise ValueError("Liczności histogramu nie mogą być ujemne.")
        n += amount
        weighted_sum += amount * level
        if amount:
            if minimum is None:
                minimum = level
            maximum = level
    if n == 0:
        return HistogramStats(0, 0.0, 0.0, 0.0, None, None)
    mean = weighted_sum / n
    # środkowe elementy uporządkowanej populacji (także dla parzystego N)
    first_position = (n - 1) // 2
    second_position = n // 2
    cursor = 0
    median_left = None
    median_right = None
    variance_sum = 0.0
    for level in range(256):
        amount = int(counts[level])
        if amount and cursor <= first_position < cursor + amount:
            median_left = level
        if amount and cursor <= second_position < cursor + amount:
            median_right = level
        cursor += amount
        variance_sum += amount * (level - mean) ** 2
    assert median_left is not None and median_right is not None
    return HistogramStats(n, mean, (median_left + median_right) / 2, (variance_sum / n) ** 0.5, minimum, maximum)
