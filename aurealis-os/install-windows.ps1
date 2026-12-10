$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Port = 8766
$Python = Get-Command python -ErrorAction SilentlyContinue
if (-not $Python) { $Python = Get-Command py -ErrorAction SilentlyContinue }
if (-not $Python) { throw "Python 3 wurde nicht gefunden. Bitte Python installieren." }
$listener = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
if (-not $listener) {
  $args = @("-m", "http.server", "$Port", "--bind", "127.0.0.1")
  Start-Process -FilePath $Python.Source -ArgumentList $args -WorkingDirectory $Root -WindowStyle Hidden
}
$ready = $false
for ($i=0; $i -lt 10; $i++) {
  try { Invoke-WebRequest -Uri "http://127.0.0.1:$Port/" -UseBasicParsing -TimeoutSec 2 | Out-Null; $ready=$true; break } catch { Start-Sleep -Seconds 1 }
}
if (-not $ready) { throw "AUREALIS OS konnte auf Port $Port nicht gestartet werden." }
Start-Process "http://127.0.0.1:$Port/"
Write-Host "AUREALIS OS erreichbar unter http://127.0.0.1:$Port/"
