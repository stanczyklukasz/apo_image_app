import numpy as np
import pytest

from apo.algorithms.arithmetic import add_constant, add_images, difference, multiply_constant
from apo.algorithms.logic import bitwise_not, bitwise_pair, mask_to_8bit, mask_to_binary


def test_add_images_two_three_five_no_uint8_wraparound():
    a = np.array([[255, 10], [0, 128]], dtype=np.uint8)
    for count in (2, 3, 5):
        assert np.array_equal(add_images([a] * count), np.clip(a.astype(np.int64) * count, 0, 255))
        safe = add_images([a] * count, saturation=False)
        assert safe.max() <= 255
        assert safe[0, 0] == (255 // count) * count
    assert a[0, 0] == 255


def test_scalar_arithmetic_saturation_and_safe_ranges():
    img = np.array([[0, 100, 200, 255]], dtype=np.uint8)
    assert add_constant(img, 100).tolist() == [[100, 200, 255, 255]]
    assert add_constant(img, -100).tolist() == [[0, 0, 100, 155]]
    assert add_constant(img, 100, saturation=False).tolist() == [[100, 200, 255, 255]]
    assert add_constant(img, -100, saturation=False).tolist() == [[0, 0, 100, 155]]
    assert multiply_constant(img, 2).tolist() == [[0, 200, 255, 255]]
    assert multiply_constant(img, 2, saturation=False).tolist() == [[0, 200, 254, 254]]
    assert multiply_constant(img, 0, saturation=False).tolist() == [[0, 0, 0, 0]]
    with pytest.raises(ValueError):
        multiply_constant(img, -2, saturation=False)


def test_differences_do_not_underflow():
    a = np.array([[10, 250]], dtype=np.uint8)
    b = np.array([[30, 4]], dtype=np.uint8)
    assert difference(a, b).tolist() == [[0, 246]]
    assert difference(a, b, absolute=True).tolist() == [[20, 246]]


def test_difference_signed_view_has_fixed_neutral_gray_and_preserves_input():
    a = np.array([[0, 5, 80, 85, 255]], dtype=np.uint8)
    b = np.array([[255, 85, 80, 5, 0]], dtype=np.uint8)
    assert difference(a, b, signed_view=True).tolist() == [[0, 88, 128, 168, 255]]
    np.testing.assert_array_equal(a, [[0, 5, 80, 85, 255]])
    np.testing.assert_array_equal(b, [[255, 85, 80, 5, 0]])
    with pytest.raises(ValueError):
        difference(a, b, absolute=True, signed_view=True)


def test_validation_rejects_color_mismatched_and_wrong_operand_count():
    gray = np.zeros((2, 2), dtype=np.uint8)
    with pytest.raises(ValueError, match="jednokanałowy"):
        add_images([gray, np.zeros((2, 2, 3), dtype=np.uint8)])
    with pytest.raises(ValueError, match="identyczną"):
        difference(gray, np.zeros((3, 2), dtype=np.uint8))
    with pytest.raises(ValueError, match="od 2 do 5"):
        add_images([gray])


def test_bitwise_truth_tables_and_mask_conversion():
    a = np.array([[0, 127, 255]], dtype=np.uint8)
    b = np.array([[255, 1, 0]], dtype=np.uint8)
    assert bitwise_not(a).tolist() == [[255, 128, 0]]
    assert bitwise_pair(a, b, "and").tolist() == [[0, 1, 0]]
    assert bitwise_pair(a, b, "or").tolist() == [[255, 127, 255]]
    assert bitwise_pair(a, b, "xor").tolist() == [[255, 126, 255]]
    mask = np.array([[0, 1], [1, 0]], dtype=np.uint8)
    assert np.array_equal(mask_to_binary(mask_to_8bit(mask)), mask)
    with pytest.raises(ValueError):
        mask_to_8bit(a)
    with pytest.raises(ValueError):
        mask_to_binary(a)
