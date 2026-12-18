"""Segmentacja GrabCut z prostokąta lub maski czterech klas."""

from dataclasses import dataclass
from enum import IntEnum
from typing import cast

import cv2
import numpy as np
from numpy.typing import NDArray

type GrabCutRectangle = tuple[int, int, int, int]


class GrabCutLabel(IntEnum):
    BACKGROUND = cv2.GC_BGD
    FOREGROUND = cv2.GC_FGD
    PROBABLE_BACKGROUND = cv2.GC_PR_BGD
    PROBABLE_FOREGROUND = cv2.GC_PR_FGD


@dataclass(frozen=True, slots=True)
class GrabCutResult:
    labels: NDArray[np.uint8]
    mask: NDArray[np.uint8]


def _bgr(image: NDArray[np.uint8]) -> NDArray[np.uint8]:
    if image.dtype != np.uint8 or not image.size:
        raise ValueError("GrabCut wymaga niepustego obrazu uint8.")
    if image.ndim == 2:
        return cast(NDArray[np.uint8], cv2.cvtColor(image, cv2.COLOR_GRAY2BGR))
    if image.ndim == 3 and image.shape[2] == 3:
        return cast(NDArray[np.uint8], cv2.cvtColor(image, cv2.COLOR_RGB2BGR))
    if image.ndim == 3 and image.shape[2] == 4:
        return cast(NDArray[np.uint8], cv2.cvtColor(image, cv2.COLOR_RGBA2BGR))
    raise ValueError("GrabCut obsługuje obrazy szare, RGB i RGBA.")


def validate_grabcut_rectangle(rectangle: GrabCutRectangle, width: int, height: int) -> None:
    x, y, w, h = rectangle
    if x < 0 or y < 0 or w <= 0 or h <= 0 or x + w > width or y + h > height:
        raise ValueError("Prostokąt musi leżeć w granicach obrazu.")
    if w * h < 5 or width * height - w * h < 5:
        raise ValueError("Zaznacz co najmniej 5 pikseli obiektu i zostaw 5 pikseli tła.")


def _foreground(labels: NDArray[np.uint8]) -> NDArray[np.bool_]:
    return (labels == GrabCutLabel.FOREGROUND) | (labels == GrabCutLabel.PROBABLE_FOREGROUND)


def grabcut(
    image: NDArray[np.uint8],
    *,
    rectangle: GrabCutRectangle | None = None,
    labels: NDArray[np.uint8] | None = None,
    iterations: int = 5,
) -> GrabCutResult:
    """Wyznacz cztery klasy i zwróć binarną maskę obiektu."""
    if not isinstance(iterations, int) or iterations < 1:
        raise ValueError("Liczba iteracji GrabCut musi wynosić co najmniej 1.")
    if (rectangle is None) == (labels is None):
        raise ValueError("Wybierz prostokąt lub maskę inicjalizacyjną GrabCut.")

    bgr = _bgr(image)
    height, width = bgr.shape[:2]
    if rectangle is not None:
        validate_grabcut_rectangle(rectangle, width, height)
        mask = np.zeros((height, width), dtype=np.uint8)
        mode = cv2.GC_INIT_WITH_RECT
    else:
        assert labels is not None
        if labels.dtype != np.uint8 or labels.shape != (height, width) or np.any(labels > 3):
            raise ValueError("Maska GrabCut musi mieć rozmiar źródła i klasy 0-3.")
        foreground_count = np.count_nonzero(_foreground(labels))
        # OpenCV inicjalizuje po pięć składowych GMM dla obiektu i tła.
        if foreground_count < 5 or labels.size - foreground_count < 5:
            raise ValueError("Maska GrabCut musi zawierać co najmniej 5 pikseli obiektu i tła.")
        mask = labels.copy()
        mode = cv2.GC_INIT_WITH_MASK

    background_model = np.zeros((1, 65), dtype=np.float64)
    foreground_model = np.zeros_like(background_model)
    cv2.grabCut(
        bgr, mask, rectangle or (0, 0, 0, 0), background_model, foreground_model, iterations, mode
    )
    return GrabCutResult(mask, _foreground(mask).astype(np.uint8) * 255)
