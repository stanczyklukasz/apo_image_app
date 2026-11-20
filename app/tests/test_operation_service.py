"""Tworzenie wyników LAB 1 w osobnych dokumentach, bez zależności GUI."""

import numpy as np
import pytest

from apo.algorithms.point import negate
from apo.application.operation_service import OperationService
from apo.domain.image_document import ImageDocument
from apo.domain.workspace import Workspace


def test_operation_result_is_new_document_and_source_intact() -> None:
    workspace = Workspace()
    source = ImageDocument(pixels=np.array([[0, 255]], dtype=np.uint8), title="oryginał")
    workspace.add(source)
    service = OperationService(workspace)
    result = service.apply(source.document_id, negate, "negacja")
    assert len(workspace.documents) == 2
    assert result.document_id != source.document_id
    assert result.path is None
    np.testing.assert_array_equal(source.pixels, [[0, 255]])
    np.testing.assert_array_equal(result.pixels, [[255, 0]])
    assert not np.shares_memory(result.pixels, source.pixels)


def test_wrong_shape_result_is_rejected_and_no_document_added() -> None:
    workspace = Workspace()
    source = ImageDocument(pixels=np.array([[42]], dtype=np.uint8))
    workspace.add(source)
    with pytest.raises(ValueError, match="wymiarach"):
        OperationService(workspace).add_result(source.document_id, "bad", np.zeros((2, 2), dtype=np.uint8))
    assert len(workspace.documents) == 1
