import numpy as np
from numpy.typing import NDArray
from PySide6.QtGui import QImage


def to_qimage(pixels: NDArray[np.uint8]) -> QImage:
    if pixels.dtype != np.uint8 or pixels.size == 0:
        raise ValueError("Expected a nonempty uint8 image.")
    if pixels.ndim == 2:
        image_format = QImage.Format.Format_Grayscale8
    elif pixels.ndim == 3 and pixels.shape[2] == 3:
        image_format = QImage.Format.Format_RGB888
    elif pixels.ndim == 3 and pixels.shape[2] == 4:
        image_format = QImage.Format.Format_RGBA8888
    else:
        raise ValueError("Expected grayscale, RGB or RGBA pixels.")

    # Typowa maska 0/1 powinna być czytelna na ekranie: wizualizujemy 1 jako biały,
    # ale w ImageDocument zachowujemy wartości 0 i 1 dla dalszych operacji bitowych.
    preview = pixels
    if pixels.ndim == 2 and np.any(pixels == 1) and np.all((pixels == 0) | (pixels == 1)):
        preview = pixels * 255
    buffer = np.ascontiguousarray(preview)
    height, width = buffer.shape[:2]
    image = QImage(buffer.data, width, height, buffer.strides[0], image_format)
    return image.copy()
