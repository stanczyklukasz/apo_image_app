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
