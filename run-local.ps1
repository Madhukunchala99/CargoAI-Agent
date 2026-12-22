$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$python = Join-Path $PSScriptRoot ".venv/Scripts/python.exe"
if (!(Test-Path $python)) { throw "Run setup-local.ps1 first." }
if (!(Test-Path ".env") -or !(Test-Path "frontend/.env.local")) { throw "Configure both environment files." }
$backend = Start-Process -FilePath $python -ArgumentList "-m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000" -WorkingDirectory $PSScriptRoot -PassThru
try {
  Start-Sleep -Seconds 2
  if ($backend.HasExited) { throw "Backend failed to start. Check port 8000 and configuration." }
  Push-Location frontend
  try { npm.cmd run dev -- --host 127.0.0.1 --port 5173 --strictPort } finally { Pop-Location }
} finally { if (!$backend.HasExited) { Stop-Process -Id $backend.Id } }
