$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$App = Join-Path $HOME ".ultima-copilot"
$Startup = [Environment]::GetFolderPath("Startup")
$Python = Get-Command py -ErrorAction SilentlyContinue
if (-not $Python) { throw "Python Launcher (py) fehlt. Installiere Python 3.9+." }
New-Item -ItemType Directory -Force -Path $App | Out-Null
Copy-Item (Join-Path $Root "agent.py") (Join-Path $App "agent.py") -Force
py -3 (Join-Path $App "agent.py") --self-test
$Bat = Join-Path $Startup "AurealisCopilot.bat"
@"
@echo off
py -3 "$App\agent.py"
"@ | Set-Content -Encoding ASCII $Bat
Write-Host "Copilot-Agent startet bei Windows-Anmeldung. Lokal: http://127.0.0.1:8766"
Write-Host "Pairing-Token: $App\config.json"
