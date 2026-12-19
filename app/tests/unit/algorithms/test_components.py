import cv2
import numpy as np
import pytest
from numpy.typing import NDArray

from apo.algorithms.components import label_binary_components


@pytest.mark.parametrize("level", [1, 255])
@pytest.mark.parametrize("dark_foreground", [False, True])
def test_components_groups_diagonal_pixels_and_selects_one_or_all(
    level: int, dark_foreground: bool
) -> None:
    expected = np.array([[1, 0, 0, 0, 1], [0, 1, 0, 0, 0]], dtype=np.uint8)
    source = expected * level
    if dark_foreground:
        source = level - source
    original = source.copy()

    objects = label_binary_components(source, dark_foreground=dark_foreground)

    assert objects.count == 2 and objects.pixel_count() == 3
    assert objects.labels.dtype == np.int32
    np.testing.assert_array_equal(objects.mask(), expected)
    label = int(objects.labels[0, 0])
    assert label == objects.labels[1, 1] and label != objects.labels[0, 4]
    assert objects.pixel_count(label) == 2
    np.testing.assert_array_equal(objects.mask(label), [[1, 0, 0, 0, 0], [0, 1, 0, 0, 0]])
    assert objects.stats[label, cv2.CC_STAT_WIDTH] == objects.stats[label, cv2.CC_STAT_HEIGHT] == 2
    np.testing.assert_array_equal(source, original)


def test_components_handles_empty_foreground_and_fully_selected_image() -> None:
    source = np.zeros((2, 3), dtype=np.uint8)

    empty = label_binary_components(source)
    full = label_binary_components(source, dark_foreground=True)

    assert empty.count == 0 and empty.pixel_count() == 0
    assert full.count == 1 and full.pixel_count(1) == 6
    np.testing.assert_array_equal(empty.mask(), source)
    np.testing.assert_array_equal(full.mask(), np.ones_like(source))
    with pytest.raises(ValueError, match="nie istnieje"):
        full.mask(0)
    with pytest.raises(ValueError, match="nie istnieje"):
        full.pixel_count(2)


@pytest.mark.parametrize(
    "source",
    [
        np.zeros((0, 1), dtype=np.uint8),
        np.zeros((2, 2, 3), dtype=np.uint8),
        np.zeros((2, 2), dtype=np.uint16),
        np.array([[0, 128, 255]], dtype=np.uint8),
        np.array([[0, 1, 255]], dtype=np.uint8),
    ],
)
def test_components_rejects_images_outside_binary_contract(source: NDArray[np.uint8]) -> None:
    with pytest.raises(ValueError, match="Najpierw wykonaj segmentację"):
        label_binary_components(source)
