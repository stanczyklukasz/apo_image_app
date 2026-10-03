"""Verify codec integration, pixel layout and independent buffer ownership."""

from pathlib import Path

import numpy as np
import pytest
from PySide6.QtGui import QImage

from apo.application.ports.image_io import ImageReader, ImageReadError
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_reader import QtImageReader
from apo.ui.image_adapter import to_qimage


@pytest.fixture(params=[QtImageReader, OpenCvImageReader], ids=["qt", "opencv"])
def reader(request: pytest.FixtureRequest) -> ImageReader:
    return request.param()


@pytest.mark.parametrize("extension", ["png", "bmp", "tif", "tiff"])
def test_lossless_read_preserves_rgb_and_padded_rows(
    tmp_path: Path, extension: str, reader: ImageReader
) -> None:
    # An RGB row with three pixels occupies nine bytes, before Qt's row padding.
    expected = np.array(
        [[[255, 0, 0], [0, 255, 0], [0, 0, 255]], [[12, 34, 56], [255, 255, 0], [0, 255, 255]]],
        dtype=np.uint8,
    )
    path = tmp_path / f"zdjęcie.{extension}"
    source = QImage(expected.data, 3, 2, 9, QImage.Format.Format_RGB888)
    assert source.save(str(path))

    actual = reader.read(path)

    np.testing.assert_array_equal(actual, expected)
    assert actual.dtype == np.uint8
    assert actual.flags.owndata and actual.flags.c_contiguous


def test_grayscale_read_preserves_values_and_padded_rows(
    tmp_path: Path, reader: ImageReader
) -> None:
    expected = np.array([[0, 128, 255], [20, 40, 60]], dtype=np.uint8)
    path = tmp_path / "szarości.png"
    source = QImage(expected.data, 3, 2, 3, QImage.Format.Format_Grayscale8)
    assert source.save(str(path))

    np.testing.assert_array_equal(reader.read(path), expected)


def test_grayscale_stored_in_rgb_file_becomes_monochrome(
    tmp_path: Path, reader: ImageReader
) -> None:
    pixels = np.array([[[0, 0, 0], [128, 128, 128], [255, 255, 255]]], dtype=np.uint8)
    path = tmp_path / "gray_rgb.png"
    source = QImage(pixels.data, 3, 1, 9, QImage.Format.Format_RGB888)
    assert source.save(str(path))

    np.testing.assert_array_equal(reader.read(path), np.array([[0, 128, 255]], dtype=np.uint8))


def test_transparency_is_kept_without_swapping_red_and_blue(
    tmp_path: Path, reader: ImageReader
) -> None:
    expected = np.array([[[255, 0, 0, 128], [0, 0, 255, 255]]], dtype=np.uint8)
    path = tmp_path / "alpha.png"
    source = QImage(expected.data, 2, 1, 8, QImage.Format.Format_RGBA8888)
    assert source.save(str(path))

    np.testing.assert_array_equal(reader.read(path), expected)


@pytest.mark.parametrize("extension", ["jpg", "jpeg"])
def test_jpeg_dimensions_and_color_with_compression_tolerance(
    tmp_path: Path, extension: str, reader: ImageReader
) -> None:
    expected = np.full((8, 9, 3), [210, 30, 70], dtype=np.uint8)
    path = tmp_path / f"photo.{extension}"
    source = QImage(expected.data, 9, 8, 27, QImage.Format.Format_RGB888)
    assert source.save(str(path), quality=100)

    actual = reader.read(path)

    assert actual.shape == expected.shape
    assert actual.dtype == np.uint8
    np.testing.assert_allclose(actual.astype(int), expected.astype(int), atol=5, rtol=0)


@pytest.mark.parametrize(
    "kind", ["missing", "empty", "corrupt", "unsupported", "high_depth_png", "high_depth_tiff"]
)
def test_invalid_or_unsupported_file_raises_read_error(
    tmp_path: Path, kind: str, reader: ImageReader
) -> None:
    path = tmp_path / "input.png"
    if kind == "empty":
        path.write_bytes(b"")
    elif kind == "corrupt":
        path.write_bytes(b"not a picture")
    elif kind == "unsupported":
        path = tmp_path / "input.ppm"
        source = QImage(3, 2, QImage.Format.Format_RGB888)
        source.fill(0)
        assert source.save(str(path))
    elif kind.startswith("high_depth"):
        if kind == "high_depth_tiff":
            path = path.with_suffix(".tif")
        source = QImage(3, 2, QImage.Format.Format_Grayscale16)
        source.fill(0)
        assert source.save(str(path))

    with pytest.raises(ImageReadError):
        reader.read(path)


def test_presentation_image_owns_pixels_and_handles_noncontiguous_input() -> None:
    original = np.array([[[255, 0, 0], [0, 0, 255], [0, 255, 0]]], dtype=np.uint8)
    selected = original[:, ::2]

    image = to_qimage(selected)
    original[:] = 0

    assert image.pixelColor(0, 0).getRgb() == (255, 0, 0, 255)
    assert image.pixelColor(1, 0).getRgb() == (0, 255, 0, 255)
