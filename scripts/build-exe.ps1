$ErrorActionPreference = 'Stop'

if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) {
    throw 'Build the Windows executable on Windows.'
}

$repoPath = Split-Path -Parent $PSScriptRoot
Push-Location -LiteralPath $repoPath
try {
    $buildArgs = @(
        'run', '--locked', '--cache-dir', 'build/uv-cache', '--with', 'pyinstaller==6.20.0',
        'python', '-m', 'PyInstaller',
        '--onefile', '--windowed', '--name', 'APO-Studio',
        '--distpath', 'dist', '--workpath', 'build/pyinstaller', '--specpath', 'build',
        'app/main.py'
    )
    uv @buildArgs
    if ($LASTEXITCODE -ne 0) {
        throw "PyInstaller failed with exit code $LASTEXITCODE."
    }

    Get-Item -LiteralPath 'dist/17821_APO-Studio.exe'
} finally {
    Pop-Location
}
