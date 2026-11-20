"""Check that codec and filesystem errors stay behind the image I/O port."""

from pathlib import Path

import cv2
import numpy as np
import pytest
from PySide6.QtGui import QImage

from apo.application.ports.image_io import ImageReadError
from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader


def test_opencv_exception_is_wrapped(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    path = tmp_path / "input.png"
    path.write_bytes(b"encoded image")

    def fail_decode(*args):
        raise cv2.error("decoder failed")

    monkeypatch.setattr(cv2, "imdecode", fail_decode)

    with pytest.raises(ImageReadError) as failure:
        OpenCvImageReader().read(path)

    assert isinstance(failure.value.__cause__, cv2.error)


def test_filesystem_error_is_wrapped(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    path = tmp_path / "input.png"
    path.write_bytes(b"encoded image")

    def fail_read(self):
        raise PermissionError("access denied")

    monkeypatch.setattr(Path, "read_bytes", fail_read)

    with pytest.raises(ImageReadError) as failure:
        OpenCvImageReader().read(path)

    assert isinstance(failure.value.__cause__, PermissionError)


def test_alpha_tiff_is_rejected_instead_of_returning_changed_colors(tmp_path: Path) -> None:
    pixels = np.array([[[255, 0, 0, 128], [0, 0, 255, 255]]], dtype=np.uint8)
    path = tmp_path / "alpha.tif"
    image = QImage(pixels.data, 2, 1, 8, QImage.Format.Format_RGBA8888)
    assert image.save(str(path))

    with pytest.raises(ImageReadError, match="TIFF z kanałem alfa"):
        OpenCvImageReader().read(path)
