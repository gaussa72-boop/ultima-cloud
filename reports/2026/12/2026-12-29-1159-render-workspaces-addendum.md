# ULTIMA Addendum — weitere Render-Workspaces, 2026-12-29 11:59 CET

## Neue Prüfung
Nach dem Workspace-One-Audit wurden die beiden weiteren verbundenen Render-Workspaces read-only abgefragt:
- Phenex / Adriano's workspace: 10 Services.
- Adriano's workspace / 30: 25 Services.
- Workspace One: 66 Services.
- Insgesamt 101 Service-Einträge über drei verbundene Workspaces. Dies ist eine Rohzahl; gleiche Marken/Apps erscheinen teils mehrfach in getrennten Workspaces und sind nicht ohne weitere Prüfung zusammenzuführen.

## Neu bestätigte geschützte Shop-Services
| Service | URL | GitHub-Repo / Branch | Runtime / Statuskonfiguration | Health / nächster Schritt |
|---|---|---|---|---|
| webshop-parfum-90dl | https://webshop-parfum-90dl.onrender.com | ariandomimate-blip/Webshop.Parfum / main | Node; npm install; npm start; Frankfurt; Render service srv-dbnoschsrm7s73a1p5rg | HealthCheckPath leer; Deployment/HTTP nicht neu geprüft; keine Änderung, kein Railway-Deploy |
| aktiv-lyca-rnmc | https://aktiv-lyca-rnmc.onrender.com | ariandomimate-blip/Aktiv-Lyca / main | Node; npm install; npm start; Frankfurt; service srv-dbnosb0u01pc73dbft0g | HealthCheckPath leer; Deployment/HTTP nicht neu geprüft; keine Änderung |
| sneaker-store-27cn | https://sneaker-store-27cn.onrender.com | ariandomimate-blip/sneaker / main | Python/Gunicorn; Frankfurt; service srv-dbroronf3r2c7395193g | HealthCheckPath leer; Deployment/HTTP nicht neu geprüft; keine Änderung |

Zusätzliche Services im Phenex-Workspace: ultima-merge-ki, willi-gauss-artist, aurealis-artist, lyrical-assassin-artist, trinity-trading, royal-palace, business-real-estate-membership.
Weitere Services im Workspace 30: ate-rea-chronik-site, astralis-app-center, sneaker-store, aktiv-lyca-standalone, drop-shipping-store, autokrypt-boerse, ate-rea-library, lichtkrieger-hub, omega-aurealis, quantum-mirror-wonderland, galactic-ai-v3-app, quantum-singularity, quantum-ki-cat-chat, ai-quantumlight, ionos-8-platform, ultraki-ai-app, ultra-ki-v2-app, quantum-ki-ultra-pro-v2, quantum-ai-app, quantum-k-app, ultima-central-bt56, ultima-central-5zeh, ultima-central-r88g, novatube-studio-vli0, ionos-ki-v2-1oki. Diese Namen belegen nur Service-Existenz; URL/Repo/Branch/Commit/Deploy/Health nicht für jeden einzeln abgerufen.

## Schutzregeln
- Parfum: Render-Service und Repository identifiziert; keine Änderungen vorgenommen. Weiterhin kein Parfum-Service im zugänglichen Railway-Projektinventar.
- Lyca und Sneaker: Services in weiteren Render-Workspaces gefunden; keine Änderungen.
- BullRun und Rothshild: keine Änderungen.
- Marken-/Datenbanktrennung bleibt bestehen.

## Release / Prüfung
- Die drei Workspaces wurden über verbundene Render-Konten abgefragt; 101 Service-Einträge insgesamt.
- Für die drei oben genannten Shopservices wurden Konfigurationen (URL, Repo, Branch, Runtime, Region, HealthCheckPath) gelesen; keine Deploy-Historie und keine Funktionsprüfung in diesem Addendum.
- Kein App-Code geändert; keine Secrets gelesen; keine Environment-Werte verändert; keine Käufe, E-Mails oder Datenbankaktionen.
- Dieser Addendum-Bericht ist ein Dokumentationscommit. Er kann aufgrund der Auto-Deploy-Konfiguration weitere Deployments des gemeinsamen ultima-cloud-Services auslösen; deren Status muss separat geprüft werden.
