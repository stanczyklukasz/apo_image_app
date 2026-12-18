import numpy as np
import pytest
from numpy.typing import NDArray

from apo.algorithms.segmentation import threshold_adaptive


@pytest.mark.parametrize(("method", "expected_center"), [("mean", 255), ("gaussian", 0)])
def test_adaptive_threshold_with_replicated_borders(method: str, expected_center: int) -> None:
    source = np.array([[0, 160, 0], [160, 100, 160], [0, 160, 0]], dtype=np.uint8)
    original = source.copy()

    mask = threshold_adaptive(source, method, 3, 0)
    inverse = threshold_adaptive(source, method, 3, 0, inverse=True)

    # At the center, the local averages are about 82 (mean) and 105 (Gaussian).
    np.testing.assert_array_equal(mask, [[0, 255, 0], [255, expected_center, 255], [0, 255, 0]])
    np.testing.assert_array_equal(inverse, 255 - mask)
    np.testing.assert_array_equal(source, original)
    assert mask.dtype == np.uint8 and not np.shares_memory(mask, source)


@pytest.mark.parametrize("level", [0, 100, 255])
def test_constant_image_obeys_c_and_strict_threshold(level: int) -> None:
    source = np.full((1, 1), level, dtype=np.uint8)

    np.testing.assert_array_equal(threshold_adaptive(source, "mean", 11, 0), [[0]])
    np.testing.assert_array_equal(threshold_adaptive(source, "mean", 11, 0.5), [[255]])
    np.testing.assert_array_equal(threshold_adaptive(source, "mean", 11, -0.5), [[0]])
    np.testing.assert_array_equal(threshold_adaptive(source, "mean", 11, -1, inverse=True), [[255]])


@pytest.mark.parametrize("method", ["mean", "gaussian"])
def test_adaptive_threshold_finds_bright_details_in_shadow_and_light(method: str) -> None:
    source = np.full((9, 15), 30, dtype=np.uint8)
    source[:, 7:] = 180
    source[4, 3] = 60
    source[4, 11] = 210
    fixed_threshold_mask = source > 100

    mask = threshold_adaptive(source, method, 3, 0)

    assert mask[4, 3] == mask[4, 11] == 255
    assert mask[4, 2] == mask[4, 10] == 0
    assert not fixed_threshold_mask[4, 3] and fixed_threshold_mask[4, 10]


@pytest.mark.parametrize(
    ("method", "block_size", "c"),
    [
        ("invalid", 3, 0),
        ("mean", 1, 0),
        ("mean", 4, 0),
        ("mean", 3.5, 0),
        ("mean", 3, float("nan")),
        ("mean", 3, float("inf")),
    ],
)
def test_adaptive_threshold_rejects_invalid_parameters(
    method: str, block_size: int, c: float
) -> None:
    with pytest.raises(ValueError):
        threshold_adaptive(np.zeros((3, 3), dtype=np.uint8), method, block_size, c)


@pytest.mark.parametrize(
    "source",
    [
        np.zeros((0, 2), dtype=np.uint8),
        np.zeros((2, 2, 3), dtype=np.uint8),
        np.zeros((2, 2), dtype=np.uint16),
    ],
)
def test_adaptive_threshold_validates_grayscale_image(source: NDArray[np.uint8]) -> None:
    with pytest.raises(ValueError, match="odcieniach szarości"):
        threshold_adaptive(source, "mean", 3, 0)
