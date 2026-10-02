# ADR-0002: PySide6 for GUI

## Status
Accepted for this repository.

## Decision
Use PySide6 for the desktop interface.

## Consequences
Qt types stay inside the UI/presentation boundary. Course algorithms receive/return NumPy arrays,
not `QImage` or `QPixmap`.
