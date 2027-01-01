$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path .venv)) { python -m venv .venv }
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\python -m pip install -r requirements.txt pyinstaller

.\.venv\Scripts\pyinstaller --noconfirm --clean --onefile --windowed `
  --name FrFrClicker `
  --icon assets\icon.ico `
  --add-data "web;web" `
  --add-data "assets;assets" `
  main.py
if ($LASTEXITCODE -ne 0) { throw "PyInstaller failed. Close FrFrClicker.exe if it is open and run build.ps1 again." }

$hash = (Get-FileHash dist\FrFrClicker.exe -Algorithm SHA256).Hash
"$hash  FrFrClicker.exe" | Set-Content dist\SHA256.txt -Encoding ascii
Write-Host ""
Write-Host "dist\FrFrClicker.exe"
Write-Host "SHA-256: $hash"
