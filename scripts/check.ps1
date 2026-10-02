$ErrorActionPreference = "Stop"
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run pyright
