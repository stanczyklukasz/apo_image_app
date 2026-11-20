"""Niezależne od GUI testy algorytmów LAB 1 na ręcznie sprawdzalnych danych."""

import numpy as np
import pytest

from apo.algorithms.histogram import count_histogram
from apo.algorithms.histogram_stats import histogram_stats
from apo.algorithms.point import (
    apply_mapping, equalize_selective, negate, requantize, stretch_linear,
    threshold_binary, threshold_inverse_gray,
)


def test_histogram_statistics_even_median_and_population_std() -> None:
    image = np.array([[0, 0], [2, 2]], dtype=np.uint8)
    stats = histogram_stats(count_histogram(image)[:, 0])
    assert stats.count == 4
    assert stats.mean == 1
    assert stats.median == 1
    assert stats.stddev == 1
    assert stats.minimum == 0
    assert stats.maximum == 2


def test_histogram_statistics_odd_median() -> None:
    image = np.array([[0, 3, 4]], dtype=np.uint8)
    stats = histogram_stats(count_histogram(image)[:, 0])
    assert stats.median == 3
    assert stats.minimum == 0
    assert stats.maximum == 4


def test_empty_manual_histogram_stats() -> None:
    stats = histogram_stats(np.zeros(256, dtype=np.int64))
    assert stats.count == 0
    assert stats.minimum is None


def test_negative_lut_is_rejected() -> None:
    counts = np.zeros(256, dtype=np.int64)
    counts[9] = -1
    with pytest.raises(ValueError, match="ujemne"):
        histogram_stats(counts)


def test_negation_does_not_modify_input() -> None:
    original = np.array([[0, 127, 255]], dtype=np.uint8)
    np.testing.assert_array_equal(negate(original), [[255, 128, 0]])
    np.testing.assert_array_equal(original, [[0, 127, 255]])


def test_requantize_two_and_four_levels() -> None:
    original = np.array([[0, 63, 64, 127, 128, 191, 192, 255]], dtype=np.uint8)
    np.testing.assert_array_equal(requantize(original, 2), [[0, 0, 0, 0, 255, 255, 255, 255]])
    np.testing.assert_array_equal(requantize(original, 4), [[0, 0, 85, 85, 170, 170, 255, 255]])
    np.testing.assert_array_equal(original, [[0, 63, 64, 127, 128, 191, 192, 255]])


@pytest.mark.parametrize("value", [1, 0, 257, -1, 2.5])
def test_quantization_rejects_bad_level_count(value: int) -> None:
    with pytest.raises(ValueError):
        requantize(np.array([[1]], dtype=np.uint8), value)


def test_both_thresholds_at_t_minus_one_t_t_plus_one() -> None:
    original = np.array([[127, 128, 129]], dtype=np.uint8)
    np.testing.assert_array_equal(threshold_binary(original, 128), [[0, 0, 255]])
    np.testing.assert_array_equal(threshold_inverse_gray(original, 128), [[127, 128, 0]])
    np.testing.assert_array_equal(original, [[127, 128, 129]])


def test_linear_stretch_full_range() -> None:
    original = np.array([[50, 75, 100]], dtype=np.uint8)
    np.testing.assert_array_equal(stretch_linear(original), [[0, 128, 255]])
    np.testing.assert_array_equal(original, [[50, 75, 100]])


def test_linear_stretch_custom_range_clips_both_sides() -> None:
    original = np.array([[0, 80, 100, 120, 250]], dtype=np.uint8)
    np.testing.assert_array_equal(
        stretch_linear(original, 80, 120, 10, 110), [[10, 10, 60, 110, 110]]
    )


def test_linear_stretch_constant_image_is_left_unchanged() -> None:
    original = np.array([[42, 42]], dtype=np.uint8)
    output = stretch_linear(original)
    np.testing.assert_array_equal(output, original)
    assert not np.shares_memory(output, original)


def test_selective_equalization_uses_histogram_cdf() -> None:
    original = np.array([[0, 0, 1, 2]], dtype=np.uint8)
    # histogram: 0→2, 1→1, 2→1; CDF = 2,3,4; D0=2/4
    # LUT: 0→0, 1→128, 2→255
    output = equalize_selective(original)
    np.testing.assert_array_equal(output, [[0, 0, 128, 255]])
    np.testing.assert_array_equal(original, [[0, 0, 1, 2]])


def test_selective_equalization_constant_image_safe() -> None:
    original = np.array([[25, 25]], dtype=np.uint8)
    np.testing.assert_array_equal(equalize_selective(original), original)


def test_invalid_image_type_rejected() -> None:
    with pytest.raises(ValueError, match="8-bitowego"):
        negate(np.zeros((2, 2, 3), dtype=np.uint8))
    with pytest.raises(ValueError, match="8-bitowego"):
        negate(np.zeros((2, 2), dtype=np.uint16))


def test_explicit_mapping_is_manual_and_does_not_change_source() -> None:
    image = np.array([[0, 127, 255]], dtype=np.uint8)
    result = apply_mapping(image, [255 - i for i in range(256)])
    np.testing.assert_array_equal(result, [[255, 128, 0]])
    assert image[0, 0] == 0


def test_selective_equalization_w1_lecture_4x5_example_scaled_to_256_levels() -> None:
    """W1 s.8: histogram 0:2, 1:5, 2:0, 3:3, 4:9, 5:1.

    W1 ilustruje M=6; nasze uint8 ma M=256, więc liczności i CDF te
    same, a wyjście wyliczamy dla 255 zamiast 5.
    """
    pixels = np.array([
        [4, 1, 5, 4, 4],
        [4, 0, 1, 4, 3],
        [4, 0, 1, 4, 3],
        [4, 1, 1, 4, 3],
    ], dtype=np.uint8)
    expected = np.array([
        [241, 71, 255, 241, 241],
        [241, 0, 71, 241, 113],
        [241, 0, 71, 241, 113],
        [241, 71, 71, 241, 113],
    ], dtype=np.uint8)
    np.testing.assert_array_equal(equalize_selective(pixels), expected)
    counts = count_histogram(pixels)
    np.testing.assert_array_equal(counts[:6, 0], [2, 5, 0, 3, 9, 1])
