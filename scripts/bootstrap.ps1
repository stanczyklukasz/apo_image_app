$ErrorActionPreference = "Stop"

if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Error "uv is not installed. Install uv first, then rerun this script."
}

uv python install 3.12
uv sync

Write-Host ""
Write-Host "APO environment is ready."
Write-Host "Run:  uv run apo"
Write-Host "Test: uv run pytest"
