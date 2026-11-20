from dataclasses import dataclass, field
from uuid import UUID

from apo.domain.image_document import ImageDocument


@dataclass(slots=True)
class Workspace:
    _documents: dict[UUID, ImageDocument] = field(default_factory=dict, init=False)
    _active_id: UUID | None = field(default=None, init=False)

    @property
    def documents(self) -> tuple[ImageDocument, ...]:
        return tuple(self._documents.values())

    @property
    def active_document(self) -> ImageDocument | None:
        return self._documents.get(self._active_id) if self._active_id is not None else None

    def get(self, document_id: UUID) -> ImageDocument:
        return self._documents[document_id]

    def add(self, document: ImageDocument) -> None:
        if document.document_id in self._documents:
            raise ValueError("Document is already open.")
        self._documents[document.document_id] = document
        self._active_id = document.document_id

    def select(self, document_id: UUID | None) -> None:
        if document_id is not None and document_id not in self._documents:
            raise KeyError(document_id)
        self._active_id = document_id

    def remove(self, document_id: UUID) -> None:
        del self._documents[document_id]
        if self._active_id == document_id:
            self._active_id = next(reversed(self._documents), None)
