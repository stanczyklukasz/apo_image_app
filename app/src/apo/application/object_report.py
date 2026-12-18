"""Dane raportu cech udostępniane oknu i eksporterowi."""

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from apo.algorithms.object_features import ObjectFeatures


@dataclass(frozen=True, slots=True)
class Measurement:
    key: str
    title: str
    value: int | float
    unit: str = ""


@dataclass(frozen=True, slots=True)
class ObjectReport:
    source: str
    selection: str
    polarity: str
    measurements: tuple[Measurement, ...]


type ObjectReportWriter = Callable[[ObjectReport, Path], None]


def describe_features(features: ObjectFeatures) -> tuple[Measurement, ...]:
    return (
        Measurement("pole_px2", "Pole powierzchni", features.area, "px²"),
        Measurement("obwod_px", "Obwód", features.perimeter, "px"),
        Measurement("aspectRatio", "aspectRatio", features.aspect_ratio),
        Measurement("extent", "extent", features.extent),
        Measurement("solidity", "solidity", features.solidity),
        Measurement(
            "equivalentDiameter_px", "equivalentDiameter", features.equivalent_diameter, "px"
        ),
        *(Measurement(name, name, value) for name, value in features.moments.items()),
    )
