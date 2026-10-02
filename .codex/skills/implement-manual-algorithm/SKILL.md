---
name: implement-manual-algorithm
description: Implement an APO image-processing algorithm explicitly with loops and transparent intermediate steps instead of ready-made OpenCV/NumPy algorithm functions.
---

Use this skill whenever a course algorithm must be implemented "ręcznie".

## Required workflow

1. Read the relevant `docs/requirements/lab-XX.md` and
   `docs/requirements/algorithm-policy.md`.
2. Write down the algorithm contract before coding: input shape/dtype, output shape/dtype,
   intensity range, supported channels, validation rules and mutation policy.
3. Start from a tiny hand-checkable example/test when possible.
4. Implement the actual course algorithm with explicit loops and named intermediate values.
5. Keep the production implementation independent from the GUI.
6. Add tests for normal, boundary and invalid cases.
7. Optionally compare against an OpenCV/reference result in tests when allowed, but never return
   that reference result from the course implementation.

## NumPy usage

NumPy is allowed for:

- `ndarray` storage;
- shape/dtype inspection;
- creating output arrays such as `zeros`, `empty`, `full`;
- scalar/indexed reads and writes;
- test fixtures and assertions.

For a manual course algorithm, do not use NumPy functions that perform the core algorithm for
us. In particular, do not replace explicit pixel/neighbourhood logic with vectorized boolean
masks, reductions, histogram/counting functions, convolution helpers or equivalent shortcuts.

## OpenCV usage

Do not use OpenCV production helpers that implement the required algorithm unless the current
lab/user explicitly permits them.

Typical forbidden shortcuts when the corresponding algorithm is meant to be manual:

- histogram: `cv2.calcHist`;
- LUT application: `cv2.LUT` when LUT application itself must be demonstrated;
- equalization: `cv2.equalizeHist`;
- thresholding: `cv2.threshold`, `cv2.adaptiveThreshold`;
- convolution: `cv2.filter2D`, ready-made blur/Gaussian operators;
- median: `cv2.medianBlur`;
- morphology: `cv2.erode`, `cv2.dilate`, `cv2.morphologyEx`;
- edge operators: ready-made Sobel/Laplacian/Canny when the current task requires manual masks.

Exceptions must come from the current lab specification or an explicit user instruction.

## Readability

Prefer code a student can explain line by line during class. A clear nested loop is better than
a clever one-liner. Comments should explain non-obvious algorithm decisions, not restate Python.

Python's `sorted()` / `list.sort()` may be used when sorting is not itself the subject of the
exercise; otherwise implement the required sorting step explicitly.
