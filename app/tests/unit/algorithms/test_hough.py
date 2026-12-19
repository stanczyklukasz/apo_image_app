from math import pi, sqrt
from typing import cast

import numpy as np
import pytest
from numpy.typing import NDArray

from apo.algorithms.hough import detect_hough, hough_lines


@pytest.mark.parametrize(
    ("direction", "expected_rho", "expected_theta"),
    [("horizontal", 47, pi / 2), ("vertical", 23, 0), ("diagonal", 9 / sqrt(2), 3 * pi / 4)],
)
def test_hough_finds_lines_in_image_coordinates(
    direction: str, expected_rho: float, expected_theta: float
) -> None:
    edges = np.zeros((96, 96), dtype=np.uint8)
    if direction == "horizontal":
        edges[47, 6:90] = 255
    elif direction == "vertical":
        edges[6:90, 23] = 255
    else:
        x = np.arange(6, 82)
        edges[x + 9, x] = 255
    source = edges.copy()
    lines = hough_lines(edges, min_votes=60)
    assert any(
        abs(rho - expected_rho) <= 1 and abs(theta - expected_theta) <= pi / 180
        for rho, theta in lines
    )
    np.testing.assert_array_equal(edges, source)


def test_min_votes_is_inclusive() -> None:
    edges = np.zeros((7, 8), dtype=np.uint8)
    edges[3] = 1
    assert hough_lines(edges, min_votes=8)
    assert not hough_lines(edges, min_votes=9)


@pytest.mark.parametrize("channels", [1, 3, 4])
def test_detect_hough_draws_visible_lines_and_preserves_input(channels: int) -> None:
    gray = np.zeros((96, 96), dtype=np.uint8)
    gray[32:36, 8:88] = 1 if channels == 1 else 255
    pixels = gray if channels == 1 else np.repeat(gray[:, :, None], channels, axis=2)
    if channels == 4:
        pixels[:, :, 3] = 255
    source = pixels.copy()
    result = detect_hough(pixels, min_votes=60)
    assert result.line_count >= 2
    assert result.pixels.dtype == np.uint8 and result.pixels.shape == pixels.shape
    preview = result.pixels if channels == 1 else result.pixels[:, :, 0]
    assert preview[31, 0] == 255 and preview[35, -1] == 255
    assert preview[0, 0] == 0
    np.testing.assert_array_equal(pixels, source)


def test_hough_handles_empty_edges_and_transparent_pixels() -> None:
    assert detect_hough(np.zeros((1, 1), dtype=np.uint8), min_votes=1).line_count == 0
    rgba = np.zeros((32, 32, 4), dtype=np.uint8)
    rgba[10:20, :, :3] = 255
    result = detect_hough(rgba, min_votes=15)
    assert result.line_count == 0 and not result.pixels[:, :, :3].any()


def test_hough_rejects_invalid_input() -> None:
    with pytest.raises(ValueError, match="liczba głosów"):
        hough_lines(np.zeros((3, 3), dtype=np.uint8), min_votes=0)
    with pytest.raises(ValueError, match="mapa krawędzi"):
        invalid_dtype = cast(NDArray[np.uint8], np.zeros((3, 3), dtype=np.int16))
        hough_lines(invalid_dtype, min_votes=1)
    with pytest.raises(ValueError, match="niepusty obraz"):
        detect_hough(np.empty((0, 5), dtype=np.uint8), min_votes=1)
    with pytest.raises(ValueError, match="RGB lub RGBA"):
        detect_hough(np.zeros((3, 3, 2), dtype=np.uint8), min_votes=1)
