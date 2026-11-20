"""Document identity, independent duplicates and metadata after saving."""

from pathlib import Path
from uuid import uuid4

import numpy as np
import pytest
from numpy.typing import NDArray

from apo.application.open_image import OpenImage
from apo.application.ports.image_io import ImageReadError, ImageWriteError
from apo.application.workspace_service import WorkspaceService


class MemoryReader:
    def read(self, path: Path) -> NDArray[np.uint8]:
        if path.name == "bad.png":
            raise ImageReadError("bad file")
        return np.array([[0, 128, 255]], dtype=np.uint8)


class MemoryWriter:
    def __init__(self) -> None:
        self.saved: dict[Path, NDArray[np.uint8]] = {}

    def write(self, pixels: NDArray[np.uint8], path: Path) -> None:
        if path.name == "bad.png":
            raise ImageWriteError("write failed")
        self.saved[path] = pixels.copy()


@pytest.fixture
def service() -> WorkspaceService:
    return WorkspaceService(OpenImage(MemoryReader()), MemoryWriter())


def test_duplicate_has_independent_pixels_and_no_source_path(service: WorkspaceService) -> None:
    original = service.open(Path("source.png"))

    duplicate = service.duplicate(original.document_id)

    assert service.workspace.active_document is duplicate
    assert duplicate.document_id != original.document_id
    assert duplicate.path is None
    assert not np.shares_memory(original.pixels, duplicate.pixels)
    np.testing.assert_array_equal(duplicate.pixels, original.pixels)
    duplicate.pixels[0, 0] = 42
    assert original.pixels[0, 0] == 0


def test_open_same_file_twice_preserves_two_independent_documents(
    service: WorkspaceService,
) -> None:
    first = service.open(Path("same.png"))
    second = service.open(Path("same.png"))

    assert first.document_id != second.document_id
    assert service.workspace.documents == (first, second)
    assert not np.shares_memory(first.pixels, second.pixels)
    with pytest.raises(ImageReadError):
        service.open(Path("bad.png"))
    assert service.workspace.documents == (first, second)
    assert service.workspace.active_document is second


def test_selection_and_close_do_not_leave_a_missing_active_document(
    service: WorkspaceService,
) -> None:
    first = service.open(Path("first.png"))
    second = service.open(Path("second.png"))
    service.select(first.document_id)
    with pytest.raises(KeyError):
        service.select(uuid4())
    assert service.workspace.active_document is first

    service.close(second.document_id)
    assert service.workspace.active_document is first
    replacement = service.open(Path("replacement.png"))
    service.close(replacement.document_id)
    assert service.workspace.active_document is first
    service.close(first.document_id)
    assert service.workspace.documents == ()
    assert service.workspace.active_document is None


def test_save_duplicate_updates_only_its_path_and_preserves_pixels(
    service: WorkspaceService,
) -> None:
    source = service.open(Path("source.png"))
    duplicate = service.duplicate(source.document_id)
    expected = duplicate.pixels.copy()

    with pytest.raises(ImageWriteError):
        service.save(duplicate.document_id)
    with pytest.raises(ImageWriteError):
        service.save(duplicate.document_id, Path("bad.png"))
    assert duplicate.path is None
    assert duplicate.name == "source.png - kopia"

    service.save(duplicate.document_id, Path("copy.png"))
    assert duplicate.path == Path("copy.png")
    assert duplicate.name == "copy.png"
    assert source.path == Path("source.png")
    np.testing.assert_array_equal(duplicate.pixels, expected)
    with pytest.raises(ImageWriteError):
        service.save(duplicate.document_id, Path("bad.png"))
    assert duplicate.path == Path("copy.png")
    assert duplicate.name == "copy.png"


def test_save_targets_requested_document_even_when_another_is_active() -> None:
    writer = MemoryWriter()
    service = WorkspaceService(OpenImage(MemoryReader()), writer)
    first = service.open(Path("first.png"))
    second = service.open(Path("second.png"))
    first.pixels[0, 0] = 37

    service.save(first.document_id)

    np.testing.assert_array_equal(writer.saved[Path("first.png")], first.pixels)
    assert Path("second.png") not in writer.saved
    assert service.workspace.active_document is second


def test_histogram_targets_requested_document_and_recounts_current_pixels(
    service: WorkspaceService,
) -> None:
    first = service.open(Path("first.png"))
    second = service.open(Path("second.png"))
    first.pixels[0, 0] = 128
    expected = np.zeros((256, 1), dtype=np.int64)
    expected[128, 0] = 2
    expected[255, 0] = 1

    np.testing.assert_array_equal(service.histogram(first.document_id), expected)
    assert service.workspace.active_document is second
    first.pixels[0, 0] = 255
    expected[128, 0] = 1
    expected[255, 0] = 2
    np.testing.assert_array_equal(service.histogram(first.document_id), expected)
    with pytest.raises(KeyError):
        service.histogram(uuid4())
