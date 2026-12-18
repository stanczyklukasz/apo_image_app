"""Tworzenie niezależnych dokumentów wynikowych bez logiki obrazu w UI."""

from collections.abc import Callable
from uuid import UUID

import numpy as np
from numpy.typing import NDArray

from apo.domain.image_document import ImageDocument
from apo.domain.workspace import Workspace


class OperationService:
    def __init__(self, workspace: Workspace) -> None:
        self._workspace = workspace

    def apply(
        self,
        source_id: UUID,
        operation: Callable[[NDArray[np.uint8]], NDArray[np.uint8]],
        label: str,
    ) -> ImageDocument:
        source = self._workspace.get(source_id)
        output = operation(source.pixels.copy())
        return self.add_result(source_id, label, output)

    def add_result(self, source_id: UUID, label: str, pixels: NDArray[np.uint8]) -> ImageDocument:
        source = self._workspace.get(source_id)
        return self._add_result(source, label, pixels, source.pixels.shape)

    def add_mask_result(
        self, source_id: UUID, label: str, pixels: NDArray[np.uint8]
    ) -> ImageDocument:
        source = self._workspace.get(source_id)
        return self._add_result(source, label, pixels, (source.height, source.width))

    def _add_result(
        self,
        source: ImageDocument,
        label: str,
        pixels: NDArray[np.uint8],
        expected_shape: tuple[int, ...],
    ) -> ImageDocument:
        if (
            not isinstance(pixels, np.ndarray)
            or pixels.dtype != np.uint8
            or pixels.shape != expected_shape
        ):
            raise ValueError("Wynik musi być tablicą uint8 o wymiarach obrazu wejściowego.")
        if not pixels.size:
            raise ValueError("Nie można dodać pustego obrazu wynikowego.")
        new_doc = ImageDocument(pixels=pixels.copy(), title=f"{source.name} - {label}")
        self._workspace.add(new_doc)
        return new_doc
