"""Output codec integration and protection of existing files on failure."""

from pathlib import Path

import numpy as np
import pytest
from PySide6.QtGui import QImageWriter

from apo.application.ports.image_io import ImageWriteError
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader
from apo.infrastructure.image_io.qt_writer import QtImageWriter


@pytest.mark.parametrize("extension", ["png", "bmp", "tif", "tiff"])
@pytest.mark.parametrize("mode", ["gray", "rgb"])
def test_lossless_save_preserves_pixels(tmp_path: Path, extension: str, mode: str) -> None:
    pixels = (
        np.array([[0, 128, 255], [20, 40, 60]], dtype=np.uint8)
        if mode == "gray"
        else np.array(
            [[[255, 0, 0], [0, 255, 0], [0, 0, 255]], [[12, 34, 56], [255, 255, 0], [0, 255, 255]]],
            dtype=np.uint8,
        )
    )
    expected = pixels.copy()
    path = tmp_path / f"zdjęcie.{extension}"

    QtImageWriter().write(pixels, path)

    np.testing.assert_array_equal(OpenCvImageReader().read(path), expected)
    np.testing.assert_array_equal(pixels, expected)


def test_alpha_survives_save_and_reopen(tmp_path: Path) -> None:
    pixels = np.array([[[255, 0, 0, 128], [0, 0, 255, 255]]], dtype=np.uint8)
    path = tmp_path / "alpha.png"

    QtImageWriter().write(pixels, path)

    np.testing.assert_array_equal(OpenCvImageReader().read(path), pixels)


@pytest.mark.parametrize("extension", ["jpg", "jpeg"])
@pytest.mark.parametrize("mode", ["gray", "rgb"])
def test_jpeg_save_preserves_shape_with_compression_tolerance(
    tmp_path: Path, extension: str, mode: str
) -> None:
    pixels = (
        np.full((8, 9), 128, dtype=np.uint8)
        if mode == "gray"
        else np.full((8, 9, 3), [210, 30, 70], dtype=np.uint8)
    )
    path = tmp_path / f"photo.{extension}"

    QtImageWriter().write(pixels, path)

    actual = OpenCvImageReader().read(path)
    assert actual.shape == pixels.shape
    np.testing.assert_allclose(actual.astype(int), pixels.astype(int), atol=5, rtol=0)


@pytest.mark.parametrize("extension", ["bmp", "jpg", "tif"])
def test_alpha_is_not_silently_lost(tmp_path: Path, extension: str) -> None:
    pixels = np.array([[[255, 0, 0, 128]]], dtype=np.uint8)
    path = tmp_path / f"alpha.{extension}"

    with pytest.raises(ImageWriteError):
        QtImageWriter().write(pixels, path)

    assert not path.exists()


def test_invalid_destination_does_not_modify_pixels_or_an_existing_file(tmp_path: Path) -> None:
    pixels = np.array([[0, 255]], dtype=np.uint8)
    invalid = tmp_path / "old.invalid"
    invalid.write_bytes(b"existing file")

    with pytest.raises(ImageWriteError):
        QtImageWriter().write(pixels, invalid)
    with pytest.raises(ImageWriteError):
        QtImageWriter().write(pixels, tmp_path / "missing_folder" / "image.png")

    assert invalid.read_bytes() == b"existing file"
    np.testing.assert_array_equal(pixels, [[0, 255]])


def test_encoder_failure_preserves_existing_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    path = tmp_path / "existing.png"
    path.write_bytes(b"original file")
    pixels = np.array([[0, 255]], dtype=np.uint8)
    monkeypatch.setattr(QImageWriter, "write", lambda *args: False)

    with pytest.raises(ImageWriteError):
        QtImageWriter().write(pixels, path)

    assert path.read_bytes() == b"original file"
