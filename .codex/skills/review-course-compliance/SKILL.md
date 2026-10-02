---
name: review-course-compliance
description: Review APO changes for course compliance, manual algorithm integrity, architecture boundaries, image-processing edge cases, and test coverage.
---

Review the current task/diff as if it will be demonstrated to the lecturer.

1. Read `AGENTS.md` and the relevant `docs/requirements/lab-XX.md`.
2. Check every requirement against the implementation. Do not infer missing requirements.
3. Search algorithm code for ready-made calls that bypass a required manual implementation.
4. Check architecture boundaries:
   - algorithm logic is not in PySide6 widgets;
   - UI does not directly implement course processing;
   - infrastructure/library-specific code is isolated;
   - no circular dependencies were introduced.
5. Check image-processing hazards:
   - `uint8` overflow/underflow;
   - BGR/RGB confusion;
   - grayscale vs color shape handling;
   - empty/invalid images;
   - incompatible image sizes for multi-image operations;
   - accidental source mutation;
   - boundary-pixel policy for neighbourhood operations.
6. Check tests use small deterministic examples and cover boundaries.
7. Run the repository checks if execution is available.

Return findings ordered by severity, with file/line references when possible. Do not rewrite code
unless the user asked for fixes.
