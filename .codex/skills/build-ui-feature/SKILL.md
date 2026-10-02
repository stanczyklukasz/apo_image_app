---
name: build-ui-feature
description: Build or modify PySide6 desktop UI for the APO app without leaking image-processing algorithms into widgets.
---

Use this skill for windows, menus, dialogs, image views, histogram views and other GUI work.

1. Read `AGENTS.md` and `docs/architecture/overview.md`.
2. Keep PySide6 classes under `apo.ui`.
3. UI should call application use cases/services rather than implement course algorithms.
4. Keep `QImage`/`QPixmap` conversion at the presentation/infrastructure boundary. Algorithms
   operate on NumPy arrays.
5. Use signals/slots for user interaction and avoid global UI state.
6. Keep the main window responsible for composition/navigation, not processing details.
7. Dialogs gather/validate user parameters and return values; algorithm modules interpret those
   values mathematically.
8. Preserve the multi-document requirement: design UI actions so more than one image/document
   can remain open and selectable.
9. Add UI tests only where they add value; keep core processing covered by fast unit tests.
10. Run repository checks before finishing.
