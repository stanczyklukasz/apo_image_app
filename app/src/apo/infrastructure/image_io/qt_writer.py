"""Encode NumPy pixels with Qt and commit the output file atomically."""

from pathlib import Path

import numpy as np
from numpy.typing import NDArray
from PySide6.QtCore import QIODevice, QSaveFile
from PySide6.QtGui import QImage, QImageWriter

from apo.application.ports.image_io import ImageWriteError


class QtImageWriter:
    def write(self, pixels: NDArray[np.uint8], path: Path) -> None:
        formats = {
            ".png": b"png",
            ".bmp": b"bmp",
            ".jpg": b"jpeg",
            ".jpeg": b"jpeg",
            ".tif": b"tiff",
            ".tiff": b"tiff",
        }
        codec = formats.get(path.suffix.lower())
        if codec is None:
            raise ImageWriteError("Wybierz rozszerzenie PNG, BMP, JPG/JPEG lub TIF/TIFF.")
        if pixels.dtype != np.uint8 or pixels.size == 0:
            raise ImageWriteError("Obraz musi być niepustą tablicą uint8.")
        if pixels.ndim == 2:
            image_format = QImage.Format.Format_Grayscale8
        elif pixels.ndim == 3 and pixels.shape[2] == 3:
            image_format = QImage.Format.Format_RGB888
        elif pixels.ndim == 3 and pixels.shape[2] == 4:
            if codec != b"png":
                raise ImageWriteError(
                    "Aby zachować wartości pikseli i kanał alfa, zapisz ten obraz jako PNG."
                )
            image_format = QImage.Format.Format_RGBA8888
        else:
            raise ImageWriteError("Obsługiwane są obrazy w szarości, RGB lub RGBA.")

        buffer = np.ascontiguousarray(pixels)
        height, width = buffer.shape[:2]
        image = QImage(buffer.data, width, height, buffer.strides[0], image_format)
        target = QSaveFile(str(path))
        if not target.open(QIODevice.OpenModeFlag.WriteOnly):
            raise ImageWriteError(f"Nie można zapisać pliku: {target.errorString()}")
        writer = QImageWriter(target, codec)
        if codec == b"jpeg":
            writer.setQuality(95)
        if not writer.write(image):
            target.cancelWriting()
            raise ImageWriteError(f"Nie można zapisać obrazu: {writer.errorString()}")
        if not target.commit():
            raise ImageWriteError(f"Nie można zakończyć zapisu: {target.errorString()}")
