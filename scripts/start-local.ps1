Param(
    [switch]$SkipInstall
)

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot

$venvPython = Join-Path $repoRoot ".venv\Scripts\python.exe"

if (-not (Test-Path $venvPython)) {
    Write-Host "[setup] Creating virtual environment..." -ForegroundColor Cyan
    py -m venv .venv
}

if (-not $SkipInstall) {
    Write-Host "[setup] Installing dependencies from requirements.txt..." -ForegroundColor Cyan
    & $venvPython -m pip install --upgrade pip
    & $venvPython -m pip install -r requirements.txt
}

$backendCommand = "Set-Location '$repoRoot'; .\.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload"
$frontendCommand = "Set-Location '$repoRoot'; .\.venv\Scripts\python.exe -m http.server 5500 --bind 127.0.0.1 --directory frontend"

Write-Host "[run] Starting backend at http://127.0.0.1:8000 ..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", $backendCommand | Out-Null

Write-Host "[run] Starting frontend at http://127.0.0.1:5500/index.html ..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendCommand | Out-Null

Write-Host "\nDone. Open: http://127.0.0.1:5500/index.html" -ForegroundColor Yellow
Write-Host "Health check: http://127.0.0.1:8000/health" -ForegroundColor Yellow