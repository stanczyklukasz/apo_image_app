from pathlib import Path

from apo.application.ports.image_io import ImageReader
from apo.domain.image_document import ImageDocument


class OpenImage:
    def __init__(self, reader: ImageReader) -> None:
        self._reader = reader

    def execute(self, path: Path) -> ImageDocument:
        pixels = self._reader.read(path)
        return ImageDocument(pixels=pixels, path=path)
