"""LAB 2 / zadania 3-5: maski wykładowe i filtry OpenCV dopuszczone w PDF.

Trzy strategie brzegowe:
  constant_input - stała n w ramce WEJŚCIA (własny padding przed splotem)
  constant_output - na brzegu WYNIKU wpisujemy n
  reflect - odbicie danych wejściowych wg cv2.BORDER_REFLECT
"""

from typing import Literal, cast

import cv2
import numpy as np
from numpy.typing import NDArray

from apo.algorithms.arithmetic import _gray

BorderMode = Literal["constant_input", "constant_output", "reflect"]


def _border(border: str, value: int) -> None:
    if border not in ("constant_input", "constant_output", "reflect"):
        raise ValueError("Nieznana strategia brzegowa.")
    if not 0 <= value <= 255:
        raise ValueError("Wartość brzegowa powinna być w zakresie 0..255.")


SMOOTHING: dict[str, NDArray[np.float64]] = {
    "mean": np.ones((3, 3), dtype=np.float64),
    "weighted": np.array([[1, 1, 1], [1, 2, 1], [1, 1, 1]], dtype=np.float64),
    "gaussian": np.array([[1, 2, 1], [2, 4, 2], [1, 2, 1]], dtype=np.float64),
}

LAPLACIAN: dict[str, NDArray[np.float64]] = {
    "laplace4": np.array([[0, -1, 0], [-1, 4, -1], [0, -1, 0]], dtype=np.float64),
    "laplace8": np.array([[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]], dtype=np.float64),
    "laplace_gauss": np.array(
        [
            [0, 0, -1, 0, 0],
            [0, -1, -2, -1, 0],
            [-1, -2, 16, -2, -1],
            [0, -1, -2, -1, 0],
            [0, 0, -1, 0, 0],
        ],
        dtype=np.float64,
    ),
}

SOBEL: dict[str, NDArray[np.float64]] = {
    "sobel_x": np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=np.float64),
    "sobel_y": np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=np.float64),
}

# Kierunki zgodnie z podstawowymi 8 kierunkami; dla każdego 3 wagi +5 i 5 wag -3.
_RING = [(-1, -1), (-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1)]
_NAMES = ["NW", "N", "NE", "E", "SE", "S", "SW", "W"]


def _kirsch_mask(direction: int) -> NDArray[np.float64]:
    matrix = np.full((3, 3), -3, dtype=np.float64)
    matrix[1, 1] = 0
    for ring_idx in ((direction - 1) % 8, direction, (direction + 1) % 8):
        y, x = _RING[ring_idx]
        matrix[y + 1, x + 1] = 5
    return matrix


KIRSCH: dict[str, NDArray[np.float64]] = {
    f"kirsch_{name.lower()}": _kirsch_mask(i) for i, name in enumerate(_NAMES)
}

KERNELS: dict[str, NDArray[np.float64]] = {
    **SMOOTHING,
    **LAPLACIAN,
    **SOBEL,
    **KIRSCH,
    # Zgodność z nazwą maski używaną przez ogólną funkcję convolution.
    "laplace_sharp": np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], dtype=np.float64),
}


def get_kernel(name: str, *, center_weight: int = 2) -> NDArray[np.float64]:
    if name not in KERNELS:
        raise ValueError(f"Nieznana maska filtra: {name}")
    kernel = KERNELS[name].copy()
    if name == "weighted":
        if not 0 <= center_weight <= 255:
            raise ValueError("Waga środka k musi być w zakresie 0..255.")
        kernel[1, 1] = center_weight
    return kernel


def _prepare_padded(
    image: NDArray[np.uint8], pad: int, border: str, value: int
) -> NDArray[np.uint8]:
    border_type = cv2.BORDER_CONSTANT if border == "constant_input" else cv2.BORDER_REFLECT
    return cast(
        NDArray[np.uint8], cv2.copyMakeBorder(image, pad, pad, pad, pad, border_type, value=value)
    )


def _apply_output_border(image: NDArray[np.uint8], pad: int, value: int) -> None:
    if pad == 0:
        return
    image[:pad, :] = value
    image[-pad:, :] = value
    image[:, :pad] = value
    image[:, -pad:] = value


def _filter_response(
    source: NDArray[np.uint8], kernel: NDArray[np.float64], radius: int, border: str, value: int
) -> NDArray[np.float64]:
    _border(border, value)
    padded = _prepare_padded(source, radius, border, value)
    response = cast(
        NDArray[np.float64],
        cv2.filter2D(padded, cv2.CV_64F, kernel, borderType=cv2.BORDER_CONSTANT),
    )
    return response[radius : radius + source.shape[0], radius : radius + source.shape[1]]


def _filter_image(
    response: NDArray[np.float64], radius: int, border: str, value: int
) -> NDArray[np.uint8]:
    result = np.clip(np.rint(response), 0, 255).astype(np.uint8)
    if border == "constant_output":
        _apply_output_border(result, radius, value)
    return result


def convolution(
    image: NDArray[np.uint8],
    kernel_name: str,
    *,
    border: str = "reflect",
    value: int = 0,
    magnitude: bool = True,
) -> NDArray[np.uint8]:
    """Jawny wybór maski i polityki brzegu."""
    if kernel_name in SMOOTHING:
        return smoothing_filter(image, kernel_name, border=border, value=value)
    kernel = get_kernel(kernel_name)
    radius = kernel.shape[0] // 2
    response = _filter_response(_gray(image), kernel, radius, border, value)
    if magnitude and kernel_name != "laplace_sharp":
        response = np.abs(response)
    return _filter_image(response, radius, border, value)


def smoothing_filter(
    image: NDArray[np.uint8],
    kernel_name: str,
    *,
    center_weight: int = 2,
    border: str = "reflect",
    value: int = 0,
) -> NDArray[np.uint8]:
    """Podziel sumę ważoną przez sumę współczynników przed kwantyzacją."""
    if kernel_name not in SMOOTHING:
        raise ValueError("Wybierz maskę wygładzającą.")
    kernel = get_kernel(kernel_name, center_weight=center_weight)
    response = _filter_response(_gray(image), kernel, 1, border, value) / kernel.sum()
    return _filter_image(response, 1, border, value)


def sharpen_filter(
    image: NDArray[np.uint8], kernel_name: str, *, border: str = "reflect", value: int = 0
) -> NDArray[np.uint8]:
    """Dodaj odpowiedź Laplasjanu ze znakiem do źródła i ogranicz do 0..255."""
    if kernel_name not in LAPLACIAN:
        raise ValueError("Wybierz maskę Laplasjanu.")
    source = _gray(image)
    kernel = LAPLACIAN[kernel_name]
    radius = kernel.shape[0] // 2
    response = _filter_response(source, kernel, radius, border, value)
    return _filter_image(source + response, radius, border, value)


def kirsch_filter(
    image: NDArray[np.uint8], direction: str, *, border: str = "reflect", value: int = 0
) -> NDArray[np.uint8]:
    """Zwróć moduł odpowiedzi dla jednego z ośmiu kierunków Kirscha."""
    kernel_name = f"kirsch_{direction.lower()}"
    if kernel_name not in KIRSCH:
        raise ValueError(f"Nieznany kierunek Kirscha: {direction}.")
    return convolution(image, kernel_name, border=border, value=value)


def sobel_gradient(
    image: NDArray[np.uint8], *, border: str = "reflect", value: int = 0
) -> NDArray[np.uint8]:
    """Moduł gradientu Sobela, dla dotychczasowych wywołań."""
    return sobel_filter(image, "magnitude", border=border, value=value)


def sobel_filter(
    image: NDArray[np.uint8], variant: str, *, border: str = "reflect", value: int = 0
) -> NDArray[np.uint8]:
    """Bezwzględna składowa Gx lub Gy bądź moduł obu odpowiedzi."""
    if variant in SOBEL:
        return convolution(image, variant, border=border, value=value)
    if variant != "magnitude":
        raise ValueError("Wybierz Gx, Gy albo moduł gradientu.")
    source = _gray(image)
    gx = _filter_response(source, SOBEL["sobel_x"], 1, border, value)
    gy = _filter_response(source, SOBEL["sobel_y"], 1, border, value)
    return _filter_image(np.hypot(gx, gy), 1, border, value)


def median_filter(
    image: NDArray[np.uint8],
    size: int,
    *,
    border: str = "reflect",
    value: int = 0,
) -> NDArray[np.uint8]:
    """Mediana z 3/5/7/9, jawne pad/crop, nie polega na domyślnym brzegu medianBlur."""
    source = _gray(image)
    _border(border, value)
    if size not in (3, 5, 7, 9):
        raise ValueError("Dozwolone okna mediany: 3, 5, 7, 9.")
    radius = size // 2
    padded = _prepare_padded(source, radius, border, value)
    filtered = cast(NDArray[np.uint8], cv2.medianBlur(padded, size))
    result = filtered[radius : radius + source.shape[0], radius : radius + source.shape[1]].copy()
    if border == "constant_output":
        _apply_output_border(result, radius, value)
    return result


def canny(image: NDArray[np.uint8], threshold_low: int, threshold_high: int) -> NDArray[np.uint8]:
    source = _gray(image)
    low, high = int(threshold_low), int(threshold_high)
    if not (0 <= low < high <= 255):
        raise ValueError("Progi Canny: 0 ≤ niski < wysoki ≤ 255.")
    return cast(NDArray[np.uint8], cv2.Canny(source, low, high))
