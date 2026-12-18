import cv2
import numpy as np
import pytest

from apo.algorithms.filters import (
    KIRSCH,
    LAPLACIAN,
    SMOOTHING,
    SOBEL,
    canny,
    convolution,
    get_kernel,
    kirsch_filter,
    median_filter,
    sobel_gradient,
)


def test_kernel_catalog_complete():
    assert len(SMOOTHING) == 3
    assert len(LAPLACIAN) == 3
    assert len(SOBEL) == 2
    assert len(KIRSCH) == 8
    assert all(np.sum(k == 5) == 3 for k in KIRSCH.values())
    assert all(np.sum(k == -3) == 5 for k in KIRSCH.values())
    assert all(int(k[1, 1]) == 0 for k in KIRSCH.values())
    assert abs(SMOOTHING["gaussian"].sum() - 1) < 1e-9
    assert abs(SMOOTHING["weighted"].sum() - 1) < 1e-9
    assert get_kernel("laplace4").shape == (3, 3)


def test_constant_image_smoothing_and_all_border_strategies():
    img = np.full((7, 7), 80, dtype=np.uint8)
    for key in SMOOTHING:
        assert np.array_equal(convolution(img, key, border="reflect"), img)
    fixed = convolution(img, "mean", border="constant_output", value=17)
    assert np.all(fixed[0, :] == 17)
    assert fixed[3, 3] == 80
    zero_pad = convolution(img, "mean", border="constant_input", value=0)
    reflected = convolution(img, "mean", border="reflect")
    assert zero_pad[0, 0] < reflected[0, 0]
    assert img[0, 0] == 80


def test_sobel_kirsch_laplace_work_and_preserve_dtype():
    img = np.zeros((9, 9), dtype=np.uint8)
    img[:, 5:] = 255
    for key in (*LAPLACIAN, *SOBEL, *KIRSCH):
        result = convolution(img, key)
        assert result.dtype == np.uint8 and result.shape == img.shape
    assert sobel_gradient(img)[4, 4] > 0
    assert sobel_gradient(np.zeros_like(img)).max() == 0


@pytest.mark.parametrize("direction", ["NW", "N", "NE", "E", "SE", "S", "SW", "W"])
def test_kirsch_filter_selects_direction(direction: str) -> None:
    source = np.zeros((3, 3), dtype=np.uint8)
    source[0, 1] = 10
    original = source.copy()

    mask = kirsch_filter(source, direction)

    expected_center = 50 if direction in ("NW", "N", "NE") else 30
    assert mask[1, 1] == expected_center
    assert mask.shape == source.shape and mask.dtype == np.uint8
    np.testing.assert_array_equal(source, original)


@pytest.mark.parametrize(
    ("border", "expected_corner"), [("reflect", 0), ("constant_input", 90), ("constant_output", 17)]
)
def test_kirsch_filter_preserves_border_policy(border: str, expected_corner: int) -> None:
    source = np.full((3, 3), 10, dtype=np.uint8)
    value = 0 if border == "constant_input" else 17

    result = kirsch_filter(source, "N", border=border, value=value)

    assert result[0, 0] == expected_corner
    assert result[1, 1] == 0


def test_kirsch_filter_rejects_non_kirsch_direction() -> None:
    with pytest.raises(ValueError, match="kierunek Kirscha"):
        kirsch_filter(np.zeros((3, 3), dtype=np.uint8), "mean")


def test_median_sizes_and_border_policy_with_impulse():
    img = np.full((17, 17), 30, dtype=np.uint8)
    img[8, 8] = 255
    for k in (3, 5, 7, 9):
        assert median_filter(img, k, border="reflect")[8, 8] == 30
        fixed = median_filter(img, k, border="constant_output", value=11)
        assert np.all(fixed[: k//2, :] == 11)
        assert fixed[8, 8] == 30
        assert median_filter(img, k, border="constant_input", value=0).shape == img.shape
    with pytest.raises(ValueError):
        median_filter(img, 4)


def test_canny_and_validation():
    img = np.zeros((64, 64), dtype=np.uint8)
    img[:, 32:] = 255
    edges = canny(img, 50, 150)
    assert edges.shape == img.shape and edges.max() == 255
    with pytest.raises(ValueError):
        canny(img, 150, 50)
    with pytest.raises(ValueError):
        convolution(img, "mean", border="unknown")
    with pytest.raises(ValueError):
        convolution(img, "missing")
