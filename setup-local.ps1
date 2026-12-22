$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (!(Test-Path ".env")) { Copy-Item ".env.example" ".env"; throw "Fill .env with your existing local credentials, then run setup again." }
if (!(Test-Path "frontend/.env.local")) { Copy-Item "frontend/.env.example" "frontend/.env.local"; throw "Fill frontend/.env.local with Firebase web config, then run setup again." }
if (!(Test-Path ".venv/Scripts/python.exe")) { py -3.12 -m venv .venv; if ($LASTEXITCODE) { throw "Python 3.12 environment creation failed." } }
$python = Join-Path $PSScriptRoot ".venv/Scripts/python.exe"
& $python -m pip install -r backend/requirements.txt
if ($LASTEXITCODE) { throw "Backend dependency installation failed." }
& $python -m scripts.setup_database
if ($LASTEXITCODE) { throw "Database setup failed; check .env and MySQL, do not rerun the old importer." }
& $python -m pip check
if ($LASTEXITCODE) { throw "Backend dependencies are inconsistent." }
Push-Location frontend
try {
  npm.cmd ci
  if ($LASTEXITCODE) { throw "Frontend dependency installation failed." }
  npm.cmd run build
  if ($LASTEXITCODE) { throw "Frontend build failed." }
} finally { Pop-Location }
Write-Host "Cargo AI 2.0 ready. Run .\run-local.ps1"
