from math import pi, sqrt
from pathlib import Path
from typing import cast

import cv2
import numpy as np
import pytest
from numpy.typing import NDArray

from apo.algorithms.components import label_binary_components
from apo.algorithms.object_features import measure_object

_FIXTURES = Path(__file__).resolve().parents[4] / "resources" / "lab4"


def test_rectangle_features_and_moments_preserve_image_coordinates() -> None:
    mask = np.zeros((6, 9), dtype=np.uint8)
    mask[:2, :3] = 1
    source = mask.copy()
    result = measure_object(mask)
    assert (result.area, result.perimeter, result.aspect_ratio) == (6, 10, 1.5)
    assert result.extent == result.solidity == 1
    assert result.equivalent_diameter == pytest.approx(sqrt(24 / pi))
    assert len(result.moments) == 24
    assert result.moments["m00"] == 6 and result.moments["m10"] == 6
    assert result.moments["m01"] == 3 and result.moments["mu20"] == 4
    assert result.moments["nu20"] == pytest.approx(1 / 9)

    shifted = measure_object(np.pad(mask, ((2, 0), (3, 0))))
    assert shifted.moments["m10"] == 24 and shifted.moments["m01"] == 15
    assert shifted.moments["mu20"] == pytest.approx(result.moments["mu20"])
    assert shifted.moments["nu20"] == pytest.approx(result.moments["nu20"])
    np.testing.assert_array_equal(mask, source)

    rotated = measure_object(np.ascontiguousarray(np.rot90(mask)))
    assert rotated.aspect_ratio == pytest.approx(1 / result.aspect_ratio)
    assert (rotated.area, rotated.perimeter) == (result.area, result.perimeter)
    scaled = measure_object(np.repeat(np.repeat(mask, 2, axis=0), 2, axis=1))
    assert (scaled.area, scaled.perimeter) == (4 * result.area, 2 * result.perimeter)
    assert scaled.equivalent_diameter == pytest.approx(2 * result.equivalent_diameter)


@pytest.mark.parametrize(
    ("pixels", "area", "perimeter", "extent", "solidity"),
    [
        ([[1]], 1, 4, 1.0, 1.0),
        ([[1, 1, 1]], 3, 8, 1.0, 1.0),
        ([[1, 0], [1, 1]], 3, 8, 3 / 4, 6 / 7),
        ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], 8, 16, 8 / 9, 8 / 9),
    ],
)
def test_pixel_edges_and_hull(
    pixels: list[list[int]], area: int, perimeter: int, extent: float, solidity: float
) -> None:
    result = measure_object(np.array(pixels, dtype=np.uint8))
    assert (result.area, result.perimeter) == (area, perimeter)
    assert result.extent == pytest.approx(extent)
    assert result.solidity == pytest.approx(solidity)


@pytest.mark.parametrize(
    "mask",
    [
        np.array([[0]], dtype=np.uint8),
        np.array([[255]], dtype=np.uint8),
        np.array([[1]], dtype=np.int16),
        np.empty((0, 2), dtype=np.uint8),
        np.ones((1, 1, 3), dtype=np.uint8),
    ],
)
def test_measurement_rejects_invalid_or_empty_mask(mask: NDArray[np.uint8]) -> None:
    with pytest.raises(ValueError):
        measure_object(mask)


@pytest.mark.parametrize(
    ("name", "count", "area", "perimeter"),
    [
        ("dwukropek", 2, 512, 128),
        ("wykrzyknik", 2, 744, 172),
        ("prostokat", 1, 512, 96),
        ("gwiazdka", 1, 2991, 448),
        ("przecinek", 1, 469, 118),
        ("srednik", 2, 665, 174),
    ],
)
def test_demo_masks(name: str, count: int, area: int, perimeter: int) -> None:
    data = np.frombuffer((_FIXTURES / f"{name}.png").read_bytes(), dtype=np.uint8)
    pixels = cv2.imdecode(data, cv2.IMREAD_GRAYSCALE)
    assert pixels is not None and pixels.dtype == np.uint8
    assert set(np.unique(pixels)) == {0, 255}
    components = label_binary_components(cast(NDArray[np.uint8], pixels))
    result = measure_object(components.mask())
    assert components.count == count
    assert (result.area, result.perimeter, result.moments["m00"]) == (area, perimeter, area)
    if name == "dwukropek":
        assert result.aspect_ratio == pytest.approx(2 / 7)
        assert result.extent == result.solidity == pytest.approx(4 / 7)
        for label in (1, 2):
            part = measure_object(components.mask(label))
            assert (part.area, part.perimeter) == (256, 64)
