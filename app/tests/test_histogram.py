"""Hand-checkable counts, supported shapes and protection of source pixels."""

import numpy as np
import pytest

from apo.algorithms.histogram import count_histogram


def test_grayscale_counts_include_zero_and_maximum_without_modifying_source() -> None:
    pixels = np.array([[0, 0], [128, 255]], dtype=np.uint8)
    original = pixels.copy()
    expected = np.zeros((256, 1), dtype=np.int64)
    expected[0, 0] = 2
    expected[128, 0] = 1
    expected[255, 0] = 1

    result = count_histogram(pixels)

    np.testing.assert_array_equal(result, expected)
    assert result.dtype == np.int64
    np.testing.assert_array_equal(pixels, original)
    assert not np.shares_memory(result, pixels)


def test_rgb_counts_are_separate_and_in_rgb_order() -> None:
    pixels = np.array([[[0, 128, 255], [0, 255, 128], [255, 128, 128]]], dtype=np.uint8)
    original = pixels.copy()
    expected = np.zeros((256, 3), dtype=np.int64)
    expected[0, 0] = 2
    expected[255, 0] = 1
    expected[128, 1] = 2
    expected[255, 1] = 1
    expected[128, 2] = 2
    expected[255, 2] = 1

    result = count_histogram(pixels)

    np.testing.assert_array_equal(result, expected)
    np.testing.assert_array_equal(result.sum(axis=0), [3, 3, 3])
    np.testing.assert_array_equal(pixels, original)


def test_rgba_counts_include_transparent_pixels_without_counting_alpha() -> None:
    pixels = np.array([[[10, 20, 30, 0], [10, 20, 30, 255]]], dtype=np.uint8)
    original = pixels.copy()
    expected = np.zeros((256, 3), dtype=np.int64)
    expected[10, 0] = 2
    expected[20, 1] = 2
    expected[30, 2] = 2

    np.testing.assert_array_equal(count_histogram(pixels), expected)
    np.testing.assert_array_equal(pixels, original)


def test_counters_do_not_overflow_at_255() -> None:
    pixels = np.full((20, 20), 255, dtype=np.uint8)
    expected = np.zeros((256, 1), dtype=np.int64)
    expected[255, 0] = 400
    np.testing.assert_array_equal(count_histogram(pixels), expected)


def test_noncontiguous_grayscale_view() -> None:
    pixels = np.array([[0, 42, 128], [255, 42, 128]], dtype=np.uint8)[:, ::2]
    assert not pixels.flags.c_contiguous
    expected = np.zeros((256, 1), dtype=np.int64)
    expected[0, 0] = 1
    expected[128, 0] = 2
    expected[255, 0] = 1
    np.testing.assert_array_equal(count_histogram(pixels), expected)


@pytest.mark.parametrize("shape", [(), (3,), (1, 2, 1), (1, 2, 2), (1, 2, 5), (1, 2, 3, 4)])
def test_invalid_shape_is_rejected(shape: tuple[int, ...]) -> None:
    with pytest.raises(ValueError, match="szarości, RGB lub RGBA"):
        count_histogram(np.zeros(shape, dtype=np.uint8))


@pytest.mark.parametrize("shape", [(0, 2), (2, 0), (0, 2, 3), (2, 0, 4)])
def test_empty_image_is_rejected(shape: tuple[int, ...]) -> None:
    with pytest.raises(ValueError, match="pustego obrazu"):
        count_histogram(np.zeros(shape, dtype=np.uint8))


@pytest.mark.parametrize("dtype", [np.uint16, np.int8, np.float64, np.bool_])
def test_invalid_dtype_is_rejected(dtype: type[np.generic]) -> None:
    with pytest.raises(ValueError, match="uint8"):
        count_histogram(np.zeros((2, 2), dtype=dtype))  # type: ignore[arg-type]


def test_rgba_histogram_option_counts_alpha_separately_without_mutating_lut_contract() -> None:
    """Tryb RGBA histogramów nie zmienia liczby kolumn w istniejącym LUT."""
    pixels = np.array(
        [[[10, 20, 30, 0], [10, 20, 100, 127], [255, 200, 30, 255]]],
        dtype=np.uint8,
    )
    original = pixels.copy()
    rgba = count_histogram(pixels, include_alpha=True)
    assert rgba.shape == (256, 4)
    np.testing.assert_array_equal(rgba.sum(axis=0), [3, 3, 3, 3])
    assert rgba[0, 3] == 1
    assert rgba[127, 3] == 1
    assert rgba[255, 3] == 1
    assert rgba[10, 0] == 2
    np.testing.assert_array_equal(count_histogram(pixels), rgba[:, :3])
    np.testing.assert_array_equal(pixels, original)


def test_alpha_option_does_not_create_alpha_on_rgb_or_grayscale() -> None:
    rgb = np.array([[[10, 20, 30]]], dtype=np.uint8)
    gray = np.array([[10]], dtype=np.uint8)
    assert count_histogram(rgb, include_alpha=True).shape == (256, 3)
    assert count_histogram(gray, include_alpha=True).shape == (256, 1)
