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
