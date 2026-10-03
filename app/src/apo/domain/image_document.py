from dataclasses import dataclass, field
from pathlib import Path
from uuid import UUID, uuid4

import numpy as np
from numpy.typing import NDArray


@dataclass(eq=False, slots=True)
class ImageDocument:
    pixels: NDArray[np.uint8]
    path: Path | None = None
    title: str | None = None
    document_id: UUID = field(default_factory=uuid4)

    @property
    def name(self) -> str:
        if self.title is not None:
            return self.title
        return self.path.name if self.path is not None else "Bez nazwy"

    @property
    def width(self) -> int:
        return self.pixels.shape[1]

    @property
    def height(self) -> int:
        return self.pixels.shape[0]
