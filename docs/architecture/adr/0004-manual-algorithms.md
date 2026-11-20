# ADR-0004: Manual implementations for course algorithms

## Status
Accepted.

## Decision
Required educational algorithms are implemented explicitly rather than delegated to ready-made
OpenCV/NumPy functions. Libraries may serve as adapters or test references unless the current lab
explicitly authorizes a library implementation.

## Rationale
The implementation must expose the actual pixel/LUT/neighbourhood processing procedure and remain
explainable during laboratory demonstrations.

## Amendment 2026-11-20

Scope is **per task**, not a blanket manual-only claim. LAB1 image-processing/histogram algorithms and LAB2 task 1 remain manual. LAB2 task 2–5 may use OpenCV as explicitly instructed between LAB2 tasks 1 and 2. More: `docs/decisions/decision-log.md` and `docs/engineering/algorithm-policy-strict.md`.
