import cv2
import numpy as np
import pytest
from numpy.typing import NDArray

from apo.algorithms.skeleton import skeletonize


@pytest.mark.parametrize("foreground", [1, 255])
def test_skeleton_thins_square_at_image_edge_and_keeps_encoding(foreground: int) -> None:
    source = np.full((4, 4), foreground, dtype=np.uint8)
    expected = np.zeros_like(source)
    expected[1, 1] = foreground

    result = skeletonize(source)

    np.testing.assert_array_equal(result, expected)
    np.testing.assert_array_equal(source, np.full_like(source, foreground))
    np.testing.assert_array_equal(skeletonize(result), result)
    assert result.dtype == np.uint8 and not np.shares_memory(result, source)


def test_skeleton_preserves_isolated_two_by_two_component() -> None:
    source = np.zeros((7, 9), dtype=np.uint8)
    source[:2, :2] = 255
    source[5, 3:] = 255
    expected = source.copy()
    expected[:2, :2] = [[255, 0], [0, 0]]

    np.testing.assert_array_equal(skeletonize(source), expected)


@pytest.mark.parametrize(
    "source",
    [
        np.zeros((3, 4), dtype=np.uint8),
        np.array([[255]], dtype=np.uint8),
        np.ones((1, 8), dtype=np.uint8),
        np.eye(7, dtype=np.uint8) * 255,
    ],
)
def test_skeleton_keeps_background_point_and_thin_lines(source: NDArray[np.uint8]) -> None:
    np.testing.assert_array_equal(skeletonize(source), source)


def test_skeleton_keeps_three_arms_of_thick_fork_connected() -> None:
    source = np.zeros((15, 15), dtype=np.uint8)
    source[:5, :] = 255
    source[:, 5:10] = 255

    result = skeletonize(source)

    assert 0 < np.count_nonzero(result) < np.count_nonzero(source)
    assert np.all(result <= source)
    assert result[:, :5].any() and result[:, 10:].any() and result[10:, :].any()
    assert cv2.connectedComponents(result, connectivity=8)[0] == 2  # object and background
    np.testing.assert_array_equal(skeletonize(result), result)


def test_skeleton_keeps_hole_in_ring_touching_image_edges() -> None:
    source = np.full((13, 13), 255, dtype=np.uint8)
    source[4:9, 4:9] = 0

    result = skeletonize(source)

    assert 0 < np.count_nonzero(result) < np.count_nonzero(source)
    assert np.all(result <= source)
    assert cv2.connectedComponents(result, connectivity=8)[0] == 2
    background = cv2.bitwise_not(np.pad(result, 1))
    assert cv2.connectedComponents(background, connectivity=4)[0] == 3  # hole, exterior and object
    np.testing.assert_array_equal(skeletonize(result), result)


@pytest.mark.parametrize(
    "source",
    [
        np.zeros((0, 2), dtype=np.uint8),
        np.zeros((2, 2, 3), dtype=np.uint8),
        np.zeros((2, 2), dtype=np.uint16),
        np.array([[0, 128, 255]], dtype=np.uint8),
        np.array([[0, 1, 255]], dtype=np.uint8),
    ],
)
def test_skeleton_rejects_input_outside_the_binary_contract(source: NDArray[np.uint8]) -> None:
    with pytest.raises(ValueError, match="Najpierw wykonaj progowanie"):
        skeletonize(source)
