"""Atomowy zapis raportu cech w formacie CSV dla polskiego Excela."""

import csv
import io
from pathlib import Path

from PySide6.QtCore import QIODevice, QSaveFile

from apo.application.object_report import ObjectReport


def write_object_report(report: ObjectReport, path: Path) -> None:
    buffer = io.StringIO(newline="")
    writer = csv.writer(buffer, delimiter=";")
    writer.writerow(("obraz", "obiekt", "polaryzacja", *(item.key for item in report.measurements)))
    source = report.source
    if source.startswith(("=", "+", "-", "@", "\t", "\r", "\n")):
        source = "'" + source
    writer.writerow(
        (
            source,
            report.selection,
            report.polarity,
            *(str(item.value).replace(".", ",") for item in report.measurements),
        )
    )

    data = buffer.getvalue().encode("utf-8-sig")
    target = QSaveFile(str(path))
    if not target.open(QIODevice.OpenModeFlag.WriteOnly):
        raise OSError(f"Nie można zapisać CSV: {target.errorString()}")
    if target.write(data) != len(data):
        error = target.errorString()
        target.cancelWriting()
        raise OSError(f"Nie można zapisać CSV: {error}")
    if not target.commit():
        raise OSError(f"Nie można zakończyć zapisu CSV: {target.errorString()}")
