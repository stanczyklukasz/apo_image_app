"""Operacje morfologiczne na obrazach szarych z elementem krzyżowym lub prostokątnym."""

from typing import cast

import cv2
import numpy as np
from numpy.typing import NDArray


def structuring_element(name: str) -> NDArray[np.uint8]:
    if name not in ("cross", "rectangle"):
        raise ValueError("Nieznany element strukturalny. Wybierz krzyż lub prostokąt.")

    shape = cv2.MORPH_CROSS if name == "cross" else cv2.MORPH_RECT
    return cast(NDArray[np.uint8], cv2.getStructuringElement(shape, (5, 5), anchor=(2, 2)))


def _engine(pixels: NDArray[np.uint8], element: str, *, erosion: bool) -> NDArray[np.uint8]:
    if (
        not isinstance(pixels, np.ndarray)
        or pixels.dtype != np.uint8
        or pixels.ndim != 2
        or not pixels.size
    ):
        raise ValueError("Wymagany jest niepusty obraz jednokanałowy uint8.")

    mask = structuring_element(element)
    operation = cv2.erode if erosion else cv2.dilate
    result = operation(
        pixels,
        mask,
        anchor=(2, 2),
        iterations=1,
        borderType=cv2.BORDER_CONSTANT,
        borderValue=255 if erosion else 0,
    )
    return cast(NDArray[np.uint8], result)


def erode(pixels: NDArray[np.uint8], element: str) -> NDArray[np.uint8]:
    return _engine(pixels, element, erosion=True)


def dilate(pixels: NDArray[np.uint8], element: str) -> NDArray[np.uint8]:
    return _engine(pixels, element, erosion=False)


def opening(pixels: NDArray[np.uint8], element: str) -> NDArray[np.uint8]:
    eroded = erode(pixels, element)
    return dilate(eroded, element)


def closing(pixels: NDArray[np.uint8], element: str) -> NDArray[np.uint8]:
    dilated = dilate(pixels, element)
    return erode(dilated, element)
