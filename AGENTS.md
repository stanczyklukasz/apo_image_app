# APO repository instructions

This repository contains a desktop image-processing application for the university course
"Algorytmy Przetwarzania Obrazów" (APO).

Treat this file as the default contract for every coding task in the repository.

## Instruction priority

1. The user's explicit task is the highest-priority task instruction.
2. Course requirements in `docs/requirements/` define what the application must do.
3. The manual-algorithm rule below may only be relaxed when the user explicitly states that
   the current course task allows a ready-made OpenCV/library implementation.
4. Architecture rules in `docs/architecture/` define module boundaries.
5. Repo-scoped Codex skills under `.codex/skills/` provide reusable workflows.

Do not invent course requirements. If the available requirement documents are incomplete or
conflicting, point this out before making a choice that would affect grading.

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

Algorithms required by the course must be implemented explicitly, step by step.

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

OpenCV/reference implementations may be used in tests as an oracle when useful, provided the
course implementation itself remains manual and the current lab does not forbid that use.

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
