"""Cechy geometryczne obiektu binarnego w jednostkach obrazu."""

from dataclasses import dataclass
from math import pi, sqrt

import cv2
import numpy as np
from numpy.typing import NDArray

MOMENT_NAMES = (
    "m00",
    "m10",
    "m01",
    "m20",
    "m11",
    "m02",
    "m30",
    "m21",
    "m12",
    "m03",
    "mu20",
    "mu11",
    "mu02",
    "mu30",
    "mu21",
    "mu12",
    "mu03",
    "nu20",
    "nu11",
    "nu02",
    "nu30",
    "nu21",
    "nu12",
    "nu03",
)


@dataclass(frozen=True, slots=True)
class ObjectFeatures:
    area: int
    perimeter: int
    aspect_ratio: float
    extent: float
    solidity: float
    equivalent_diameter: float
    moments: dict[str, float]


def _pixel_hull_area(mask: NDArray[np.uint8]) -> float:
    rows = np.flatnonzero(mask.any(axis=1))
    left = mask.argmax(axis=1)[rows]
    right = (mask.shape[1] - 1) - mask[:, ::-1].argmax(axis=1)[rows]
    # Skrajne piksele każdego wiersza zawierają wszystkie narożniki potrzebne otoczce.
    extremes = np.column_stack((np.concatenate((left, right)), np.tile(rows, 2)))
    corners = np.array(((0, 0), (1, 0), (0, 1), (1, 1)), dtype=np.int32)
    points = (extremes[:, None, :] + corners).reshape(-1, 2).astype(np.int32)
    return float(cv2.contourArea(cv2.convexHull(points)))


def measure_object(mask: NDArray[np.uint8]) -> ObjectFeatures:
    """Zmierz wybraną maskę 0/1, zachowując jej współrzędne obrazu."""
    if mask.ndim != 2 or mask.dtype != np.uint8 or not mask.size or mask.max() > 1:
        raise ValueError("Pomiar obiektu wymaga niepustej maski 0/1.")
    moments = cv2.moments(mask, binaryImage=True)
    area = int(moments["m00"])
    if area == 0:
        raise ValueError("Brak pikseli obiektu do pomiaru.")

    _, _, width, height = cv2.boundingRect(mask)
    horizontal_pairs = np.count_nonzero(mask[:, :-1] & mask[:, 1:])
    vertical_pairs = np.count_nonzero(mask[:-1, :] & mask[1:, :])
    perimeter = 4 * area - 2 * int(horizontal_pairs + vertical_pairs)

    return ObjectFeatures(
        area=area,
        perimeter=perimeter,
        aspect_ratio=width / height,
        extent=area / (width * height),
        solidity=area / _pixel_hull_area(mask),
        equivalent_diameter=sqrt(4 * area / pi),
        moments={name: moments[name] for name in MOMENT_NAMES},
    )
