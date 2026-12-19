# LAB3 task 3 - morphology

## Goal
Add ImageWindow menu `Lab 3` and a modal morphology dialog for erosion,
dilation, opening and closing using cross/rectangle 5x5 elements.

## Course requirements
`docs/Lab3_APOZ2026_2027.pdf`, task 3 (2 points), and
`docs/requirements/lab-03.md`, Z3 / L3-008..010. User approved implementation
of this task before formal LAB2 release; other LAB3 tasks remain out of scope.

## Constraints
Manual pixel/neighbourhood loops, no OpenCV morphology or NumPy reductions.
No new dependencies. Preserve About, LAB1 and LAB2. No global UI redesign.

## Current state
WindowManager binds tools and workers to document IDs. LAB2 has a modeless
parameter dialog and creates results via OperationService. LAB3 is not implemented.
Baseline: 137 pytest pass; Ruff 90 issues; format 26 files; Pyright 27 errors.

## Design
Contract: nonempty 2D uint8 ndarray input/output, same shape and range 0..255,
new output storage, source never modified. Binary inputs retain their encoding.
Minimum/maximum are computed over active offsets in a centered 5x5 element.
Skip outside-image samples (neutral 255 for erosion, 0 for dilation).
Opening = erosion then dilation; closing = dilation then erosion.

`algorithms/morphology.py`: manual primitives and compositions.
`application/morphology.py`: dispatch and validate operation names.
`ui/lab3_window.py`: source caption, operation, element, matrix, run/close.
`ui/image_window.py`, `ui/window_manager.py`: menu, source-bound window-modal
dialog, worker and new result document. Accept closes dialog after submission,
unlocking the source while the worker computes. Tools tracked by WindowManager.

## Implementation steps
1. Add hand-checked, boundary, validation, reference and integration tests; observe failure.
2. Implement algorithms/application dispatch and run focused unit tests.
3. Implement modal UI/menu/worker integration and run focused GUI tests.
4. Update documentation, requirements/backlog status and checkpoint honestly.
5. Run full pytest, Ruff, format and Pyright; distinguish existing failures.

## Tests and verification
Tiny point/cross/rectangle, grayscale row, singleton borders, impulse and hole;
all four operations against OpenCV as test-only oracle; invalid shape/dtype/names;
source unchanged and independent result. GUI: modal menu entry, matrix updates,
source binding when another document is selected, worker result, closing lifecycle,
RGB menu disabled. Manual Windows smoke remains required.

## Progress
- [x] Read requirements and existing integration.
- [x] Write tests and observe missing-feature failures.
- [x] Implement manual algorithms and dispatch.
- [x] Implement and test modal UI/integration.
- [x] Update documentation and run full checks.

## Decisions / deviations
Explicit user request overrides default modeless tool design for this dialog.
No implementation of LAB3 tasks 1, 2 or 4. No release acceptance or tag.

## Result

Subsequent user-requested revision: replace production manual loops with OpenCV
getStructuringElement/erode/dilate, preserve the existing API and neutral borders.
Replace the test oracle with independent pixel loops and remove only morphology
from the manual-policy protected list. Update documentation/decision log and run
all repository checks. This explicit exception does not cover other course tasks.

Revision completed: morphology/GUI/policy 34 PASS; tracked regression suite 169 PASS
with both pre-existing untracked LAB2 W2 test files explicitly ignored. Full pytest
errors at collection on missing `kirsch_filter` in `test_lab2_w2_review.py`.
Changed algorithm/test Ruff and format PASS. Repository Ruff 91 issues, format
29 files, Pyright 32 errors outside the changed morphology. User's LAB2 files untouched.

Original implementation result:
Delivered task 3 only, including menu/dialog, manual algorithms, source-bound
worker results, cancellation and document-closing regression coverage.
Full pytest: 169 PASS on Windows / Qt offscreen. New modules pass Ruff and format.
Repository Ruff: 90 errors; format: 26 files; Pyright: 27 errors, matching baseline.
Manual Windows desktop smoke NOT_RUN; no release accepted or tagged.
