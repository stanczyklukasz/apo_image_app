"""Regresja: przezroczyste PNG nie może stracić A przy jednolitych R=G=B."""

import cv2
import numpy as np

from apo.infrastructure.image_io.opencv_reader import OpenCvImageReader


def test_rgba_grayscale_colors_keep_alpha(tmp_path) -> None:
    source_rgba = np.array(
        [[[50, 50, 50, 0], [50, 50, 50, 127], [50, 50, 50, 255]]],
        dtype=np.uint8,
    )
    bgra = source_rgba[:, :, [2, 1, 0, 3]]
    ok, encoded = cv2.imencode(".png", bgra)
    assert ok
    path = tmp_path / "transparent_grays.png"
    path.write_bytes(encoded.tobytes())
    decoded = OpenCvImageReader().read(path)
    assert decoded.shape == (1, 3, 4)
    np.testing.assert_array_equal(decoded, source_rgba)
