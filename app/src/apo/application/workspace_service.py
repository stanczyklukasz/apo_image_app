from pathlib import Path
from uuid import UUID

import numpy as np
from numpy.typing import NDArray

from apo.algorithms.histogram import count_histogram
from apo.application.object_report import ObjectReport, ObjectReportWriter
from apo.application.open_image import OpenImage
from apo.application.ports.image_io import ImageWriteError, ImageWriter
from apo.domain.image_document import ImageDocument
from apo.domain.workspace import Workspace


class WorkspaceService:
    def __init__(
        self,
        open_image: OpenImage,
        writer: ImageWriter,
        *,
        object_report_writer: ObjectReportWriter | None = None,
    ) -> None:
        self._open_image = open_image
        self._writer = writer
        self._object_report_writer = object_report_writer
        self.workspace = Workspace()

    def open(self, path: Path) -> ImageDocument:
        document = self._open_image.execute(path)
        self.workspace.add(document)
        return document

    def select(self, document_id: UUID | None) -> None:
        self.workspace.select(document_id)

    def close(self, document_id: UUID) -> None:
        self.workspace.remove(document_id)

    def duplicate(self, document_id: UUID) -> ImageDocument:
        source = self.workspace.get(document_id)
        document = ImageDocument(pixels=source.pixels.copy(), title=f"{source.name} - kopia")
        self.workspace.add(document)
        return document

    def histogram(self, document_id: UUID) -> NDArray[np.int64]:
        """
            :param document_id:
            :return: the count of pixels in each histogram.
        """
        document = self.workspace.get(document_id)
        return count_histogram(document.pixels)

    def save(self, document_id: UUID, path: Path | None = None) -> None:
        document = self.workspace.get(document_id)
        target = path if path is not None else document.path
        if target is None:
            raise ImageWriteError("Wybierz nazwę pliku dla tego obrazu.")
        self._writer.write(document.pixels, target)
        document.path = target
        document.title = None

    def save_object_report(self, report: ObjectReport, path: Path) -> None:
        if self._object_report_writer is None:
            raise OSError("Eksport CSV jest niedostępny.")
        self._object_report_writer(report, path)
