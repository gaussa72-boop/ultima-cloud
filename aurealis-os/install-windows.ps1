$ErrorActionPreference = "Stop"
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$Port = 8766
$Python = Get-Command py -ErrorAction SilentlyContinue
if (-not $Python) { $Python = Get-Command python -ErrorAction SilentlyContinue }
if (-not $Python) { Write-Host "Python 3 fehlt. Bitte zuerst Python 3 installieren."; exit 1 }
$Existing = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
if (-not $Existing) {
  Start-Process -FilePath $Python.Source -ArgumentList "-m http.server $Port --bind 127.0.0.1" -WorkingDirectory $Here -WindowStyle Hidden
  Start-Sleep -Seconds 2
}
Start-Process "http://127.0.0.1:$Port/"
Write-Host "AUREALIS OS geöffnet. Lokaler Server läuft auf Port $Port."
