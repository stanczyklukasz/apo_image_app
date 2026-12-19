"""Regresja po uwagach prowadzącej: maski w wykładzie W2, strona 2."""

import numpy as np
import pytest

from apo.algorithms.filters import (
    KIRSCH,
    LAPLACIAN,
    get_kernel,
    kirsch_filter,
    sharpen_filter,
    smoothing_filter,
    sobel_filter,
)


@pytest.mark.parametrize("kernel,divisor", [("mean", 9), ("weighted", 10), ("gaussian", 16)])
def test_smoothing_explicit_normalisation(kernel, divisor):
    image = np.zeros((7, 7), dtype=np.uint8)
    image[3, 3] = 160
    result = smoothing_filter(image, kernel)
    expected = round(160 * get_kernel(kernel)[1, 1] / divisor)
    assert result[3, 3] == expected
    assert image[3, 3] == 160  # obraz źródłowy nie jest mutowany


def test_smoothing_adjustable_centre_weight():
    image = np.zeros((7, 7), dtype=np.uint8)
    image[3, 3] = 240
    assert get_kernel("weighted", center_weight=7)[1, 1] == 7
    assert get_kernel("weighted")[1, 1] == 2  # modyfikacja nie dotyka katalogu
    assert smoothing_filter(image, "weighted", center_weight=2)[3, 3] == 48
    assert smoothing_filter(image, "weighted", center_weight=4)[3, 3] == 80
    with pytest.raises(ValueError):
        smoothing_filter(image, "weighted", center_weight=-1)


def test_exact_w2_laplacian_kernels():
    np.testing.assert_array_equal(
        LAPLACIAN["laplace4"], [[0, -1, 0], [-1, 4, -1], [0, -1, 0]]
    )
    np.testing.assert_array_equal(
        LAPLACIAN["laplace8"], [[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]]
    )
    np.testing.assert_array_equal(
        LAPLACIAN["laplace_gauss"],
        [
            [0, 0, -1, 0, 0],
            [0, -1, -2, -1, 0],
            [-1, -2, 16, -2, -1],
            [0, -1, -2, -1, 0],
            [0, 0, -1, 0, 0],
        ],
    )
    assert {kernel.shape for kernel in LAPLACIAN.values()} == {(3, 3), (5, 5)}
    assert all(np.sum(k) == 0 for k in LAPLACIAN.values())


@pytest.mark.parametrize("key", tuple(LAPLACIAN))
def test_sharpen_preserves_flat_image_instead_of_edge_map(key):
    constant = np.full((9, 9), 80, dtype=np.uint8)
    output = sharpen_filter(constant, key)
    np.testing.assert_array_equal(output, constant)


@pytest.mark.parametrize("key", tuple(LAPLACIAN))
def test_sharpen_adds_original_and_laplacian_response(key):
    source = np.full((11, 11), 80, dtype=np.uint8)
    source[5, 5] = 85
    output = sharpen_filter(source, key)
    center = LAPLACIAN[key].shape[0] // 2
    assert output[5, 5] == 85 + int(LAPLACIAN[key][center, center] * 5)
    assert output[0, 0] == 80
    assert source[5, 5] == 85


@pytest.mark.parametrize("direction", ["NW", "N", "NE", "E", "SE", "S", "SW", "W"])
def test_kirsch_eight_directions(direction):
    kernel = get_kernel(f"kirsch_{direction.lower()}")
    assert kernel[1, 1] == 0
    assert len({tuple(x.flatten()) for x in KIRSCH.values()}) == 8
    if direction == "N":
        assert np.all(kernel[0, :] == 5)
    if direction == "E":
        assert np.all(kernel[:, 2] == 5)
    assert (kernel == 5).sum() == 3
    assert (kernel == -3).sum() == 5
    source = np.zeros((9, 9), dtype=np.uint8)
    source[4, 4] = 200
    out = kirsch_filter(source, direction)
    assert out.shape == source.shape and out.dtype == np.uint8
    assert source[4, 4] == 200
    assert out.max() > 0


@pytest.mark.parametrize("variant", ["sobel_x", "sobel_y", "magnitude"])
def test_sobel_variants_and_three_borders(variant):
    source = np.tile(np.arange(8, dtype=np.uint8) * 22, (8, 1))
    for border in ("constant_input", "constant_output", "reflect"):
        out = sobel_filter(source, variant, border=border, value=17)
        assert out.shape == source.shape and out.dtype == np.uint8
        if border == "constant_output":
            assert (out[0, :] == 17).all()
        if variant == "sobel_y" and border == "reflect":
            assert out.max() == 0


def test_sobel_gradient_is_combination_of_both_directions():
    source = np.zeros((13, 13), dtype=np.uint8)
    source[4:, 6:] = 100
    gx = sobel_filter(source, "sobel_x")
    gy = sobel_filter(source, "sobel_y")
    combined = sobel_filter(source, "magnitude")
    assert combined[4, 6] >= max(gx[4, 6], gy[4, 6])
    assert combined[0, 0] == 0


@pytest.mark.parametrize("key", ["laplace4", "laplace8", "laplace_gauss"])
def test_sharp_all_three_border_strategies(key):
    source = np.full((9, 9), 90, dtype=np.uint8)
    for border in ("constant_input", "constant_output", "reflect"):
        out = sharpen_filter(source, key, border=border, value=12)
        assert out[4, 4] == 90
        if border == "constant_output":
            radius = LAPLACIAN[key].shape[0] // 2
            assert (out[:radius, :] == 12).all()
            assert (out[:, :radius] == 12).all()


def test_unknown_operation_variants_are_rejected():
    src = np.ones((9, 9), dtype=np.uint8)
    for func in (
        lambda: smoothing_filter(src, "laplace4"),
        lambda: sharpen_filter(src, "mean"),
        lambda: kirsch_filter(src, "invalid"),
        lambda: sobel_filter(src, "invalid"),
    ):
        with pytest.raises(ValueError):
            func()
