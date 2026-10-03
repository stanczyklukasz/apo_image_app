# ADR-0001: Python 3.14.5 + uv

## Status
Accepted.

## Decision
Use Python 3.14.5, pinned in `.python-version`, and `uv` for environment/dependency management.
Keep project compatibility in the Python 3.14 series; configure ruff and pyright for Python 3.14.

## Rationale
The user explicitly selected Python 3.14.5 on 03.10.2026, replacing the original Python 3.12
baseline. Use the existing interpreter and keep instructions, bootstrap and tool configuration
consistent with that choice. The bootstrap reads `.python-version` to install the pinned version.
