"""Boundary between opening a document and decoding its file."""

from pathlib import Path
from typing import Protocol

import numpy as np
from numpy.typing import NDArray


class ImageReadError(Exception):
    """The file cannot be decoded into a supported image."""


class ImageReader(Protocol):
    def read(self, path: Path) -> NDArray[np.uint8]: ...


class ImageWriteError(Exception):
    """Image pixels cannot be saved to the selected file."""


class ImageWriter(Protocol):
    def write(self, pixels: NDArray[np.uint8], path: Path) -> None: ...
