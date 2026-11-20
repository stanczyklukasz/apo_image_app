# APO repository instructions

This repository contains a desktop image-processing application for the university course
"Algorytmy Przetwarzania Obrazów" (APO).

Treat this file as the default contract for every coding task in the repository.

## Instruction priority

1. The user's explicit task is the highest-priority task instruction.
2. Course requirements in `docs/requirements/` define what the application must do.
3. The manual-algorithm rule may be relaxed **only for specific tasks allowed in the current PDF** and accepted in `docs/decisions/decision-log.md`: LAB2 task 2–5 currently allow OpenCV; LAB1 processing/histogram and LAB2 task 1 do not.
4. Architecture rules in `docs/architecture/` define module boundaries.
5. Repo-scoped Codex skills under `.codex/skills/` provide reusable workflows.

Do not invent course requirements. If the available requirement documents are incomplete or
conflicting, point this out before making a choice that would affect grading.

## Frozen user-facing text — non-negotiable

**DO NOT MODIFY THE CONTENT OR TITLE of the "O programie" (About) dialog, including spelling, punctuation, line breaks, and author details.** Source-of-truth and SHA-256 snapshot: `docs/engineering/about-dialog-immutable.md`, original: `app/src/apo/ui/main_window.py::_show_about`. When migrating the About action into the launcher, reuse the exact text and protect it with a regression test (ticket `GUI-000`). Updating the checksum to accommodate an accidental change is forbidden.

## Target GUI design (implemented in source, pending Windows GUI QA)

Read `docs/design/ux-ui-spec.md` and `docs/architecture/adr/0005-launcher-native-windows.md` before UI work. The desired design is **small launcher + independent top-level ImageWindow per document + modeless ToolWindow, coordinated by WindowManager**. Do **not** build a monolithic central tabs/QSplitter/grid/dock workspace as the target. The bootstrap runs a launcher and top-level `ImageWindow` via `WindowManager` with independent tool windows. `QMdiArea` is no longer on the startup path; `document_window.py` is legacy. `GUI-000..004`, `UX-001` are implemented in source but require Windows GUI QA. Before further work read `CHECKPOINT.md` and `docs/LAB2_IMPLEMENTATION_STATUS.md`.

## Tekst i układ interfejsu (przyjęta konwencja)

- We wszystkich nowych i zmienianych napisach interfejsu aplikacji stosuj zwykły znak `-` zamiast długich pauz (U+2014 / U+2013) i typograficznego minusa (U+2212).
- Nie przywracaj osobnego menu `Progowanie` do okna obrazu: progowanie jest przy histogramie w menu `Analiza`.
- Nie przywracaj informacyjnego panelu komentarzy w oknie LAB 2, szczególnie notatek o implementacji, OpenCV i numerach zadań.
- Nie usuwaj ważnych pól parametrów, wyświetlania macierzy filtra ani walidacji.
- Tytuł i treść `O programie` pozostają pod ochroną bez wyjątku.

## Technology baseline

Use:

- Python 3.14.5 (pinned in `.python-version`)
- `uv` for environment and dependency management
- NumPy as the canonical in-memory image array representation
- PySide6 for the desktop GUI
- OpenCV where explicitly allowed by course requirements or for non-algorithmic integration
- pytest for tests
- ruff for linting/formatting
- pyright for static type checking

Do not add a new runtime dependency unless the user explicitly asks for it or the current
requirement makes it necessary.

## Architecture

Use a pragmatic layered/modular architecture:

- `apo.ui` — PySide6 widgets, windows, dialogs and presentation adapters.
- `apo.application` — use cases and orchestration.
- `apo.domain` — application state and domain models such as `ImageDocument`, image metadata
  and workspace state.
- `apo.algorithms` — course image-processing algorithms. Keep them deterministic and isolated.
- `apo.infrastructure` — file I/O and external-library adapters.

Dependency rules:

- UI may depend on application and domain types.
- UI must not implement image-processing algorithms.
- Application may depend on domain and algorithms.
- Infrastructure implements ports owned by application/domain.
- Algorithms must not depend on PySide6, UI classes, filesystem code or application services.
- Domain must not depend on UI.
- Avoid circular imports.

Read `docs/architecture/overview.md` before significant structural changes.

## Manual course algorithms — critical rule

Algorithms that the course **requires to be manual** must be implemented explicitly, step by step. For LAB2 task 2–5, OpenCV calls are allowed by the PDF instruction preceding task 2; keep documented inputs/parameters and tests. Do not apply this exception to LAB1 or LAB2 task 1.

For those implementations:

- iterate over pixels/neighbourhoods explicitly when that is the subject of the exercise;
- build histogram counts and LUT values explicitly;
- keep intermediate variables readable enough to explain during class;
- do not replace the required algorithm with a high-level NumPy/OpenCV/SciPy/Pillow call;
- do not hide the algorithm behind vectorized expressions when the point of the task is to
  demonstrate the pixel-by-pixel procedure.

Examples of forbidden shortcuts for a manual histogram task include `cv2.calcHist`,
`numpy.histogram`, `numpy.bincount`, and equivalent ready-made counting APIs.

Examples of forbidden shortcuts for a manual equalization task include `cv2.equalizeHist` or
using a ready-made library equalization operation as the production implementation.

OpenCV/reference implementations may be used as a test oracle for manual tasks when suitable; production OpenCV algorithms are allowed only in LAB2 tasks 2–5 at this checkpoint, with documented evidence. Detailed source precedence and open decisions live in CHECKPOINT.md.

The detailed policy is in `docs/requirements/algorithm-policy.md`.

## Image data rules

- Canonical algorithm input/output is `numpy.ndarray`.
- Be explicit about shape, channel count and dtype.
- Do not mutate source image arrays unless the use case explicitly calls for in-place behavior.
- Image operations should normally create a new result image/document.
- Guard against `uint8` overflow/underflow explicitly where relevant.
- Be explicit about OpenCV BGR vs GUI/display RGB ordering.
- Validate dimensional compatibility before multi-image operations.

## Coding style

- Prefer small cohesive modules and functions.
- Use type hints for public functions and important internal functions.
- Prefer `dataclass` for simple data models.
- Avoid unnecessary abstract factories, repositories, DI containers and framework-like plumbing.
- Add abstractions only after a real second implementation/use case appears.
- Keep UI state out of algorithm modules.
- Keep algorithm code easy to present on a whiteboard.
- Do not perform unrelated refactors during a lab task.

## Tests

Every course algorithm must have unit tests.

Prefer tiny deterministic matrices whose expected result can be checked by hand. When the
lecture provides an input matrix and expected output, encode that example as a regression test.

For algorithm work, test at least:

- normal case;
- boundary values such as 0 and max intensity;
- dtype/range behavior;
- invalid input when meaningful;
- source image is not modified unless intended.

Before finishing a task, run:

```powershell
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run pyright
```

If a check cannot run, state why instead of pretending it passed.

## Current LAB2 checkpoint

The user explicitly authorized moving to LAB2 despite pending formal LAB1 Windows QA. LAB2 code is implemented provisionally; complete Windows QA before claiming v0.2.0. Read `docs/engineering/lab2-gui-smoke.md`. Do not change About text or LAB1 threshold/LUT behavior.

## Planning

For a small, local change, implement directly.

For a multi-module feature, architectural change, or work expected to take more than a short
coding session, create/update an ExecPlan under `.agent/plans/` using `.agent/PLANS.md`.

## Codex skills

Use the repo-scoped skills when relevant:

- `$implement-course-feature` — normal lab/application feature work.
- `$implement-manual-algorithm` — algorithm that must be written explicitly.
- `$build-ui-feature` — PySide6 UI work.
- `$review-course-compliance` — grading/requirements-oriented review.

## Definition of done

A task is done when:

- the requested behavior works;
- architecture boundaries are preserved;
- manual-algorithm constraints are respected;
- tests cover new algorithmic behavior;
- checks pass or failures are explicitly reported;
- documentation is updated when a behavior, dependency or architectural decision changes.

## GUI migration safety

- Keep document data in `WorkspaceService`, window handles/context in `WindowManager`, algorithms outside UI.
- Bind per-window operations to **that ImageWindow's document_id**; multi-image operations select explicit operand IDs.
- Keep `HistogramToolWindow` modeless with manual `QPainter` bars; do not hide mandatory threshold controls away from the visible histogram.
- Test closing documents/tools/launcher independently, multi-monitor behavior if available, full screen, and all zoom shortcuts.
- NEVER change `O programie` title/text (see frozen contract above).

## Mandatory handoff checkpoint

**Before working on any ticket, read `CHECKPOINT.md`, `docs/decisions/decision-log.md`, and `docs/engineering/codex-handoff.md`.** The original lab PDFs are present in `docs/` and outrank planning prose. Current active lab is LAB1; do not begin LAB2 work until LAB1 v0.1.0 is accepted.

## Aktualny UX-03 (obowiązuje od bieżącego checkpointu)

- Launcher tylko otwiera obrazy, pokazuje listę i podstawowe menu Okna; narzędzia w menu ImageWindow. Nie przywracać zbędnych przycisków i napisów w launcherze.
- Dla RGB są 3 osobne okna histogramów; dla RGBA są 4 (R/G/B/A). Każde okno rysuje ręcznie przez HistogramPlot/QPainter.
- `HistogramWindow` dla szarości z progowaniem, `LutDialog` i dokładna treść `O programie` mają pozostać niezmienione.
- Przed wydaniem LAB1 uruchomić pełny smoke i pytest na Windows 11.

## LAB 2 - stały układ okna (UX)

Dialog LAB 2 (`ui/lab2_window.py`) jest podzielony na nieruchomy nagłówek, przewijany środek oraz nieruchomą stopkę. Kolejność: operacja, obraz A, wymagane dodatkowe obrazy, parametry, przyciski `Wykonaj - nowy obraz` i `Zamknij`. Nie umieszczaj przycisku odświeżania listy obrazów przy operacjach jednoargumentowych. Długie nazwy źródła nie mogą zwiększać wysokości nagłówka. Zachowuj ten układ przy dalszych zmianach LAB 2.
