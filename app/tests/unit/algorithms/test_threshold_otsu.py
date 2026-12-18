import cv2
import numpy as np
import pytest
from numpy.typing import NDArray

from apo.algorithms.segmentation import threshold_otsu


def test_otsu_maximizes_between_class_variance_and_preserves_input() -> None:
    source = np.array([[10, 10, 40], [41, 200, 201]], dtype=np.uint8)
    original = source.copy()

    threshold, mask = threshold_otsu(source)

    assert threshold == 41
    np.testing.assert_array_equal(mask, [[0, 0, 0], [0, 255, 255]])
    assert mask.dtype == np.uint8
    assert not np.shares_memory(mask, source)
    np.testing.assert_array_equal(source, original)


@pytest.mark.parametrize(
    ("levels", "expected_threshold", "expected_mask"),
    [
        ([20, 20, 200, 200], 20, [0, 0, 255, 255]),
        ([254, 255], 254, [0, 255]),
    ],
)
def test_otsu_separates_two_brightness_levels(
    levels: list[int], expected_threshold: int, expected_mask: list[int]
) -> None:
    threshold, mask = threshold_otsu(np.array([levels], dtype=np.uint8))

    assert threshold == expected_threshold
    np.testing.assert_array_equal(mask, [expected_mask])


def test_otsu_uses_opencv_choice_when_splits_have_equal_variance() -> None:
    source = np.array([[0, 100, 200]], dtype=np.uint8)
    expected_threshold, _ = cv2.threshold(source, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)

    threshold, mask = threshold_otsu(source)

    assert 0 <= threshold < 200
    assert threshold == expected_threshold
    expected = [[0, 255, 255]] if threshold < 100 else [[0, 0, 255]]
    np.testing.assert_array_equal(mask, expected)


@pytest.mark.parametrize("level", [0, 42, 255])
def test_otsu_constant_image_uses_its_level_and_produces_black_mask(level: int) -> None:
    source = np.full((2, 3), level, dtype=np.uint8)

    threshold, mask = threshold_otsu(source)

    assert threshold == level
    np.testing.assert_array_equal(mask, np.zeros_like(source))


@pytest.mark.parametrize(
    "source",
    [
        np.zeros((0, 2), dtype=np.uint8),
        np.zeros((2, 2, 3), dtype=np.uint8),
        np.zeros((2, 2), dtype=np.uint16),
    ],
)
def test_otsu_requires_nonempty_uint8_grayscale(source: NDArray[np.uint8]) -> None:
    with pytest.raises(ValueError, match="odcieniach szarości"):
        threshold_otsu(source)
