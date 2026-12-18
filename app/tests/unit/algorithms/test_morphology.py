"""Hand-checked morphology and an independent pixel-by-pixel test oracle."""

from typing import cast

import numpy as np
import pytest
from numpy.typing import NDArray

from apo.algorithms.morphology import closing, dilate, erode, opening
from apo.application.morphology import apply_morphology


def _reference_extrema(
    source: NDArray[np.uint8], element: str, *, erosion: bool
) -> NDArray[np.uint8]:
    height, width = source.shape
    result = np.empty_like(source)
    for y in range(height):
        for x in range(width):
            neighbors = [
                int(source[y + dy, x + dx])
                for dy in range(-2, 3)
                for dx in range(-2, 3)
                if (element == "rectangle" or dy == 0 or dx == 0)
                and 0 <= y + dy < height
                and 0 <= x + dx < width
            ]
            result[y, x] = min(neighbors) if erosion else max(neighbors)
    return result


@pytest.mark.parametrize("element", ["cross", "rectangle"])
def test_dilation_of_one_point_has_selected_5x5_footprint(element: str) -> None:
    source = np.zeros((9, 9), dtype=np.uint8)
    source[4, 4] = 255
    expected = np.zeros_like(source)
    if element == "cross":
        expected[2:7, 4] = 255
        expected[4, 2:7] = 255
    else:
        expected[2:7, 2:7] = 255
    np.testing.assert_array_equal(dilate(source, element), expected)


def test_erosion_distinguishes_cross_from_rectangle() -> None:
    source = np.zeros((9, 9), dtype=np.uint8)
    source[2:7, 4] = 255
    source[4, 2:7] = 255
    expected = np.zeros_like(source)
    expected[4, 4] = 255
    np.testing.assert_array_equal(erode(source, "cross"), expected)
    assert not erode(source, "rectangle").any()


def test_grayscale_extrema_ignore_samples_outside_image() -> None:
    source = np.array([[10, 80, 30, 200, 90]], dtype=np.uint8)
    np.testing.assert_array_equal(erode(source, "rectangle"), [[10, 10, 10, 30, 30]])
    np.testing.assert_array_equal(dilate(source, "rectangle"), [[80, 200, 200, 200, 200]])


@pytest.mark.parametrize("element", ["cross", "rectangle"])
def test_opening_removes_point_and_closing_fills_hole(element: str) -> None:
    point = np.zeros((9, 9), dtype=np.uint8)
    point[4, 4] = 255
    hole = np.full((9, 9), 255, dtype=np.uint8)
    hole[4, 4] = 0
    np.testing.assert_array_equal(opening(point, element), np.zeros_like(point))
    np.testing.assert_array_equal(closing(hole, element), np.full_like(hole, 255))


@pytest.mark.parametrize("operation", ["erode", "dilate", "opening", "closing"])
@pytest.mark.parametrize("element", ["cross", "rectangle"])
def test_singleton_and_binary_encoding_are_preserved(operation: str, element: str) -> None:
    for value in (0, 1, 127, 255):
        source = np.array([[value]], dtype=np.uint8)
        result = apply_morphology(source, operation=operation, element=element)
        np.testing.assert_array_equal(result, source)
        assert result.dtype == np.uint8
        assert not np.shares_memory(result, source)


@pytest.mark.parametrize("operation", ["erode", "dilate", "opening", "closing"])
@pytest.mark.parametrize("element", ["cross", "rectangle"])
def test_all_operations_match_reference_without_mutating_source(
    operation: str, element: str
) -> None:
    source = np.random.default_rng(17).integers(0, 256, (11, 13), dtype=np.uint8)
    original = source.copy()
    erosion_first = operation in ("erode", "opening")
    expected = _reference_extrema(source, element, erosion=erosion_first)
    if operation in ("opening", "closing"):
        expected = _reference_extrema(expected, element, erosion=not erosion_first)
    result = apply_morphology(source, operation=operation, element=element)
    np.testing.assert_array_equal(result, expected)
    np.testing.assert_array_equal(source, original)
    assert result.shape == source.shape and result.dtype == np.uint8
    assert not np.shares_memory(result, source)


@pytest.mark.parametrize(
    "source",
    [
        [],
        np.zeros((0, 3), dtype=np.uint8),
        np.zeros((2, 3, 3), dtype=np.uint8),
        np.zeros((2, 3), dtype=np.float64),
        np.zeros((2, 3), dtype=np.uint16),
    ],
)
def test_invalid_image_is_rejected(source: object) -> None:
    for algorithm in (erode, dilate, opening, closing):
        with pytest.raises(ValueError, match="uint8"):
            algorithm(cast(NDArray[np.uint8], source), "cross")


def test_invalid_operation_and_element_are_rejected() -> None:
    source = np.zeros((3, 3), dtype=np.uint8)
    with pytest.raises(ValueError, match="operacja"):
        apply_morphology(source, operation="unknown", element="cross")
    with pytest.raises(ValueError, match="element"):
        erode(source, "unknown")
