import numpy as np
import pytest
from numpy.typing import NDArray

from apo.algorithms.segmentation import threshold_range


def test_threshold_range_includes_both_bounds_and_preserves_input() -> None:
    source = np.array([[0, 79, 80, 100], [120, 121, 250, 255]], dtype=np.uint8)
    original = source.copy()

    mask = threshold_range(source, 80, 120)

    np.testing.assert_array_equal(mask, [[0, 0, 255, 255], [255, 0, 0, 0]])
    assert mask.dtype == np.uint8
    assert not np.shares_memory(mask, source)
    np.testing.assert_array_equal(source, original)


@pytest.mark.parametrize(
    ("lower", "upper", "expected"),
    [
        (0, 255, [255, 255, 255]),
        (0, 0, [255, 0, 0]),
        (128, 128, [0, 255, 0]),
        (255, 255, [0, 0, 255]),
    ],
)
def test_threshold_range_supports_full_range_and_equal_bounds(
    lower: int, upper: int, expected: list[int]
) -> None:
    source = np.array([[0, 128, 255]], dtype=np.uint8)

    np.testing.assert_array_equal(threshold_range(source, lower, upper), [expected])


@pytest.mark.parametrize(("value", "expected"), [(79, 0), (80, 255), (120, 255), (121, 0)])
def test_threshold_range_supports_single_pixel(value: int, expected: int) -> None:
    source = np.array([[value]], dtype=np.uint8)

    np.testing.assert_array_equal(threshold_range(source, 80, 120), [[expected]])


@pytest.mark.parametrize(("lower", "upper"), [(-1, 120), (80, 256), (121, 120), (80.5, 120)])
def test_threshold_range_rejects_invalid_bounds(lower: int, upper: int) -> None:
    source = np.array([[80]], dtype=np.uint8)

    with pytest.raises(ValueError):
        threshold_range(source, lower, upper)


@pytest.mark.parametrize(
    "source",
    [
        np.zeros((2, 0), dtype=np.uint8),
        np.zeros((2, 2, 3), dtype=np.uint8),
        np.zeros((2, 2), dtype=np.uint16),
    ],
)
def test_threshold_range_requires_nonempty_uint8_grayscale(source: NDArray[np.uint8]) -> None:
    with pytest.raises(ValueError, match="odcieniach szarości"):
        threshold_range(source, 80, 120)
