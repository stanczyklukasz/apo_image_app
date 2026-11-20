from pathlib import Path
from typing import cast

import cv2
import numpy as np
from numpy.typing import NDArray

from apo.application.ports.image_io import ImageReadError


class OpenCvImageReader:
    def read(self, path: Path) -> NDArray[np.uint8]:
        if not path.is_file():
            raise ImageReadError("Wybrany plik nie istnieje lub nie jest zwykłym plikiem.")

        if path.suffix.lower() not in {".png", ".bmp", ".jpg", ".jpeg", ".tif", ".tiff"}:
            raise ImageReadError("Obsługiwane formaty obrazów to PNG, BMP, JPG/JPEG i TIF/TIFF.")

        # Reading bytes through pathlib supports Unicode paths on Windows.
        try:
            encoded = np.frombuffer(path.read_bytes(), dtype=np.uint8)
        except OSError as error:
            raise ImageReadError("Nie można odczytać wybranego pliku.") from error

        if encoded.size == 0:
            raise ImageReadError("Wybrany plik jest pusty.")

        try:
            decoded = cv2.imdecode(encoded, cv2.IMREAD_UNCHANGED)
        except cv2.error as error:
            raise ImageReadError("Nie można zdekodować wybranego obrazu.") from error

        if decoded is None or decoded.size == 0:
            raise ImageReadError("Nie można zdekodować wybranego obrazu.")

        if decoded.dtype != np.uint8:
            raise ImageReadError(
                "Obsługiwane są obrazy 8-bitowe na kanał. Zapisz obraz w tej wersji."
            )

        if decoded.ndim == 2:
            return cast(NDArray[np.uint8], decoded.copy())

        if decoded.ndim != 3 or decoded.shape[2] not in (3, 4):
            raise ImageReadError("Obsługiwane są obrazy w szarości, RGB lub RGBA.")

        if decoded.shape[2] == 4 and path.suffix.lower() in (".tif", ".tiff"):
            raise ImageReadError(
                "TIFF z kanałem alfa nie jest obecnie obsługiwany. Użyj obrazu PNG."
            )

        height, width, channels = decoded.shape
        pixels = np.empty((height, width, channels), dtype=np.uint8)
        is_grayscale = channels == 3

        # Explicit channel copying: BGR -> RGB / BGRA -> RGBA, without cvtColor.
        for row in range(height):
            for column in range(width):
                pixels[row, column, 0] = decoded[row, column, 2]
                pixels[row, column, 1] = decoded[row, column, 1]
                pixels[row, column, 2] = decoded[row, column, 0]
                if (
                    decoded[row, column, 0] != decoded[row, column, 1]
                    or decoded[row, column, 1] != decoded[row, column, 2]
                ):
                    is_grayscale = False
                if channels == 4:
                    pixels[row, column, 3] = decoded[row, column, 3]

        # Dla RGBA zachowaj kanał alfa nawet wtedy, gdy R=G=B.
        if is_grayscale and channels == 3:
            grayscale = np.empty((height, width), dtype=np.uint8)
            for row in range(height):
                for column in range(width):
                    grayscale[row, column] = pixels[row, column, 0]
            return grayscale

        return pixels
