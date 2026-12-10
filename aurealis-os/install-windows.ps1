$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Port = 8766
$Url = "http://127.0.0.1:$Port/"
$Python = Get-Command python -ErrorAction SilentlyContinue
if (-not $Python) { $Python = Get-Command py -ErrorAction SilentlyContinue }
if (-not $Python) { throw "Python 3 wurde nicht gefunden." }
try { Invoke-WebRequest -Uri $Url -UseBasicParsing -TimeoutSec 2 | Out-Null } catch { Start-Process -FilePath $Python.Source -ArgumentList @("-m","http.server","$Port","--bind","127.0.0.1","--directory",$Root) -WindowStyle Hidden }
$ready=$false
for($i=0;$i -lt 12;$i++){try{Invoke-WebRequest -Uri $Url -UseBasicParsing -TimeoutSec 2|Out-Null;$ready=$true;break}catch{Start-Sleep 1}}
if(-not $ready){throw "AUREALIS lokaler Dienst nicht erreichbar."}
$Edge=Get-Command msedge -ErrorAction SilentlyContinue
if($Edge){Start-Process $Edge.Source -ArgumentList @("--app=$Url")}else{Start-Process $Url}
Write-Host "AUREALIS läuft im App-Fenster. Fenster schließen = zurück zu Windows."
