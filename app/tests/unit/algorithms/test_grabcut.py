import numpy as np
import pytest
from numpy.typing import NDArray

from apo.algorithms.grabcut import GrabCutLabel, grabcut


@pytest.mark.parametrize("channels", ["gray", "rgb", "rgba"])
def test_grabcut_rectangle_extracts_object_and_preserves_input(channels: str) -> None:
    if channels == "gray":
        source = np.full((32, 40), 30, dtype=np.uint8)
        source[9:23, 12:28] = 180
    else:
        # These RGB foreground and background colors have the same grayscale value.
        source = np.full((32, 40, 3), (0, 129, 0), dtype=np.uint8)
        source[9:23, 12:28] = (255, 0, 0)
        if channels == "rgba":
            source = np.dstack((source, np.full((32, 40), 128, dtype=np.uint8)))
    original = source.copy()
    expected = np.zeros((32, 40), dtype=np.uint8)
    expected[9:23, 12:28] = 255

    result = grabcut(source, rectangle=(7, 5, 26, 22), iterations=2)

    np.testing.assert_array_equal(result.mask, expected)
    np.testing.assert_array_equal(source, original)
    assert result.mask.dtype == np.uint8 and result.labels.dtype == np.uint8
    assert result.labels[0, 0] == GrabCutLabel.BACKGROUND


def test_grabcut_mask_refines_definite_labels_without_mutating_previous_mask() -> None:
    source = np.full((32, 40), 30, dtype=np.uint8)
    source[9:23, 12:28] = 180
    initial = grabcut(source, rectangle=(7, 5, 26, 22), iterations=1)
    labels = initial.labels.copy()
    labels[14, 16] = GrabCutLabel.BACKGROUND
    labels[6, 9] = GrabCutLabel.FOREGROUND
    original = labels.copy()

    result = grabcut(source, labels=labels, iterations=2)

    assert result.mask[14, 16] == 0 and result.mask[6, 9] == 255
    assert result.mask[17, 22] == 255 and result.mask[0, 0] == 0
    np.testing.assert_array_equal(labels, original)
    assert set(np.unique(result.mask)) == {0, 255}


@pytest.mark.parametrize("rectangle", [(0, 0, 10, 10), (1, 1, 2, 2), (-1, 0, 5, 5), (1, 1, 10, 10)])
def test_grabcut_rejects_invalid_rectangles(rectangle: tuple[int, int, int, int]) -> None:
    with pytest.raises(ValueError):
        grabcut(np.zeros((10, 10), dtype=np.uint8), rectangle=rectangle)


def test_grabcut_validates_mask_classes_and_samples() -> None:
    source = np.zeros((10, 10), dtype=np.uint8)
    with pytest.raises(ValueError, match="klasy"):
        grabcut(source, labels=np.full_like(source, 255))
    with pytest.raises(ValueError, match="5 pikseli"):
        grabcut(source, labels=np.zeros_like(source))
    with pytest.raises(ValueError, match="klasy"):
        grabcut(source, labels=np.zeros((9, 10), dtype=np.uint8))


def test_grabcut_validates_input_and_initialization_mode() -> None:
    source = np.zeros((10, 10), dtype=np.uint8)
    with pytest.raises(ValueError, match="prostokąt lub maskę"):
        grabcut(source)
    with pytest.raises(ValueError, match="iteracji"):
        grabcut(source, rectangle=(1, 1, 8, 8), iterations=0)


@pytest.mark.parametrize("source", [np.zeros((10, 10), dtype=np.uint16)])
def test_grabcut_rejects_non_uint8_image(source: NDArray[np.uint8]) -> None:
    with pytest.raises(ValueError, match="uint8"):
        grabcut(source, rectangle=(1, 1, 8, 8))
