"""Decode image files using Qt, returning owned NumPy arrays without OpenCV."""

from pathlib import Path

import numpy as np
from numpy.typing import NDArray
from PySide6.QtGui import QImage, QImageReader

from apo.application.ports.image_io import ImageReadError


class QtImageReader:
    def read(self, path: Path) -> NDArray[np.uint8]:
        if not path.is_file():
            raise ImageReadError("Wybrany plik nie istnieje lub nie jest zwykłym plikiem.")

        reader = QImageReader(str(path))
        reader.setDecideFormatFromContent(True)
        reader.setAutoTransform(True)

        if not reader.canRead():
            raise ImageReadError(f"Nie można odczytać obrazu: {reader.errorString()}")
        if bytes(reader.format().data()).lower() not in {
            b"png",
            b"bmp",
            b"jpg",
            b"jpeg",
            b"tif",
            b"tiff",
        }:
            raise ImageReadError("Obsługiwane formaty obrazów to PNG, BMP, JPG/JPEG i TIF/TIFF.")

        image = reader.read()
        if image.isNull():
            raise ImageReadError(f"Nie można odczytać obrazu: {reader.errorString()}")
        if image.format() == QImage.Format.Format_Grayscale16 or image.depth() > 32:
            raise ImageReadError(
                "Obsługiwane są obrazy 8-bitowe na kanał. Zapisz obraz w tej wersji."
            )

        if image.hasAlphaChannel():
            image = image.convertToFormat(QImage.Format.Format_RGBA8888)
            channels = 4
        elif image.isGrayscale():
            image = image.convertToFormat(QImage.Format.Format_Grayscale8)
            channels = 1
        else:
            image = image.convertToFormat(QImage.Format.Format_RGB888)
            channels = 3

        # Qt may pad each row. Only its actual pixel bytes belong in the document.
        rows = np.frombuffer(image.constBits(), dtype=np.uint8).reshape(
            image.height(), image.bytesPerLine()
        )
        pixel_bytes = rows[:, : image.width() * channels]
        shape = (
            (image.height(), image.width())
            if channels == 1
            else (image.height(), image.width(), channels)
        )
        # The array must outlive the temporary QImage and must not share its storage.
        return pixel_bytes.reshape(shape).copy()
