$ErrorActionPreference = "Stop"

if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Error "uv is not installed. Install uv first, then rerun this script."
}

$repoPath = Split-Path -Parent $PSScriptRoot
$pythonVersionPath = Join-Path $repoPath ".python-version"
$apoPythonVersion = (Get-Content -LiteralPath $pythonVersionPath -Raw).Trim()

uv python install $apoPythonVersion
if ($LASTEXITCODE -ne 0) {
    throw "Python $apoPythonVersion installation failed."
}

uv sync --project $repoPath
if ($LASTEXITCODE -ne 0) {
    throw "APO environment synchronization failed."
}

Write-Host ""
Write-Host "APO environment is ready."
Write-Host "Run:  uv run apo"
Write-Host "Test: uv run pytest"
