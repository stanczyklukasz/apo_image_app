"""Standardowa transformata Hougha na krawędziach przygotowanych przez Canny."""

from dataclasses import dataclass
from math import ceil, cos, hypot, pi, sin
from typing import cast

import cv2
import numpy as np
from numpy.typing import NDArray

from apo.algorithms.filters import canny


@dataclass(frozen=True, slots=True)
class HoughResult:
    pixels: NDArray[np.uint8]
    line_count: int


def hough_lines(edges: NDArray[np.uint8], *, min_votes: int) -> tuple[tuple[float, float], ...]:
    """Zwróć pary (rho w px, theta w radianach) dla jednokanałowej mapy krawędzi."""
    if edges.dtype != np.uint8 or edges.ndim != 2 or not edges.size:
        raise ValueError("Wymagana jest niepusta mapa krawędzi uint8.")
    if not 1 <= min_votes <= np.iinfo(np.int32).max:
        raise ValueError("Minimalna liczba głosów musi być dodatnia i mieścić się w int32.")
    # OpenCV porównuje głosy ściśle z progiem. W formularzu próg jest włącznie.
    lines = cv2.HoughLines(edges, 1, pi / 180, min_votes - 1)
    if lines is None:
        return ()
    return tuple((float(rho), float(theta)) for rho, theta in lines.reshape(-1, 2))


def detect_hough(pixels: NDArray[np.uint8], *, min_votes: int) -> HoughResult:
    """Znajdź proste i narysuj je na mapie krawędzi w formacie kanałów źródła."""
    if pixels.dtype != np.uint8 or not pixels.size:
        raise ValueError("Wymagany jest niepusty obraz uint8 w szarości, RGB lub RGBA.")
    if pixels.ndim == 2:
        gray = pixels * 255 if pixels.max() == 1 else pixels
    elif pixels.ndim == 3 and pixels.shape[2] == 3:
        gray = cv2.cvtColor(pixels, cv2.COLOR_RGB2GRAY)
    elif pixels.ndim == 3 and pixels.shape[2] == 4:
        gray = cv2.cvtColor(pixels, cv2.COLOR_RGBA2GRAY)
        gray = cv2.multiply(gray, pixels[:, :, 3], scale=1 / 255)
    else:
        raise ValueError("Wymagany jest obraz w szarości, RGB lub RGBA.")

    edges = canny(cast(NDArray[np.uint8], gray), 50, 150)
    lines = hough_lines(edges, min_votes=min_votes)
    preview = cv2.convertScaleAbs(edges, alpha=96 / 255)
    height, width = preview.shape
    length = ceil(hypot(width, height))
    for rho, theta in lines:
        normal_x, normal_y = cos(theta), sin(theta)
        x, y = rho * normal_x, rho * normal_y
        dx, dy = -length * normal_y, length * normal_x
        start = (round(x - dx), round(y - dy))
        end = (round(x + dx), round(y + dy))
        visible, start, end = cv2.clipLine((0, 0, width, height), start, end)
        if visible:
            cv2.line(preview, start, end, 255)

    if pixels.ndim == 3:
        conversion = cv2.COLOR_GRAY2RGB if pixels.shape[2] == 3 else cv2.COLOR_GRAY2RGBA
        preview = cv2.cvtColor(preview, conversion)
    return HoughResult(cast(NDArray[np.uint8], preview), len(lines))
