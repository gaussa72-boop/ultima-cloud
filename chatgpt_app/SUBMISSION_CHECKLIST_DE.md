# ChatGPT App / Plugin Directory – Einreichungscheckliste AUREALIS OS

Stand der Recherche: 10. Dezember 2026. OpenAI verwendet in den aktuellen Entwicklerunterlagen den Plugin-/Directory-Einreichungsprozess. Vorgaben vor jeder Einreichung erneut prüfen.

## Aktuelle technische Voraussetzungen
- [ ] Stabiler, öffentlich erreichbarer HTTPS-MCP-Endpunkt mit Streamable HTTP, typischerweise `/mcp`.
- [ ] Domainverifizierung über den im Portal erzeugten `/.well-known/openai-apps-challenge`-Nachweis.
- [ ] OAuth-Authentifizierung nach dem unterstützten Einreichungsverfahren. Öffentliche Remote-MCP-Einreichungen unterstützen keine API Keys, festen Bearer Tokens oder nichtleeren statischen Server-Header.
- [ ] OAuth-Konfiguration vollständig: Authorization URL, Token URL und unterstützter Client-Modus; Secrets niemals in das ZIP aufnehmen.
- [ ] Tool-Scan im Dashboard erfolgreich und aktuell; Toolschemas und Annotationen korrekt.
- [ ] MCP-Tool-Annotationen `readOnlyHint`, `openWorldHint`, `destructiveHint` jeweils wahrheitsgemäß und mit Begründung.
- [ ] Öffentliche Website, Support-URL, Datenschutzerklärung und Nutzungsbedingungen jeweils als HTTPS-URL.
- [ ] Demo-Aufzeichnung mit den wichtigsten Anwendungsfällen und Tools.
- [ ] Genau fünf positive und drei negative Testfälle für das initiale MCP-App-Review; positive Tests enthalten erwartete Toolnamen und beobachtbares erwartetes Verhalten.
- [ ] Release Notes und vollständige Listing-Metadaten.

## Listing-Metadaten (aktuelle veröffentlichungsbezogene Vorgaben)
- [ ] Paketname, semantische Version, Anzeigename und Kurzbeschreibung innerhalb der Feldlimits.
- [ ] Langbeschreibung maximal 4.000 Zeichen.
- [ ] Entwicklername, Kategorie, bis zu 20 Fähigkeiten und bis zu drei Starter-Prompts.
- [ ] Website-, Support-, Privacy- und Terms-URLs.
- [ ] Logo/Icons und Screenshots nach den aktuellen Asset-Vorgaben.
- [ ] Entwickler- oder Unternehmensidentität verifiziert; erforderliche Policy-Attestierungen erledigt.

## Qualität, Sicherheit und Datenschutz
- [ ] Fokussierte App-Jobs statt unübersichtlichem Funktionsumfang.
- [ ] Direkte, indirekte, Edge-Case- und Out-of-Scope-Tests.
- [ ] Outputs enthalten nur für die Anfrage notwendige Daten; keine Tokens, Passwörter oder unnötigen IDs/Logs.
- [ ] Datenschutzrichtlinie bildet alle tatsächlich zurückgegebenen personenbezogenen Daten und Datenflüsse ab.
- [ ] Mandantentrennung, Widerruf, Löschung und Export getestet.
- [ ] Keine beliebigen Shell-Befehle; lokale Aktionen nur über feste Allowlist und explizite Bestätigung.
- [ ] Keine Geld-, Krypto- oder Investmenttransaktionen über die App.
- [ ] Incident Response, Support und Versions-/Rollback-Prozess definiert.

## Lizenz und Vermarktung
- [ ] Lizenzvertrag und Produktbedingungen rechtlich geprüft.
- [ ] Preise, Steuern, Verbraucherrechte und Rückerstattungsprozess klar.
- [ ] Externer Lizenz-Checkout anhand der dann gültigen OpenAI-Regeln und lokaler Rechtslage geprüft.
- [ ] Keine Aussage über In-App-Monetarisierung oder OpenAI-Umsatzbeteiligung ohne offizielle Grundlage.
- [ ] Marken- und Domainprüfung durchgeführt; Drittanbieter-Lizenzen inventarisiert.

## Blockierende Punkte des aktuellen Prototyps
- [ ] Der derzeitige Server nutzt einen festen Bearer-Token. Das ist nur für lokale Entwicklung/geschützte Tests gedacht und für eine öffentliche Remote-MCP-Einreichung nicht zulässig. Vor Einreichung durch unterstütztes OAuth ersetzen.
- [ ] Noch kein öffentliches HTTPS-Hosting oder Domainnachweis.
- [ ] Noch keine Chat-native UI.
- [ ] Noch keine Nutzer-/Mandantenverwaltung.
- [ ] Datenschutzerklärung enthält Platzhalter und ist nicht veröffentlichungsfähig.
- [ ] Website, Support und Terms fehlen als veröffentlichte Seiten.
- [ ] Testfälle, Demo-Aufzeichnung, Release Notes und Tool-Scan fehlen.
- [ ] Lizenzportal und Checkout fehlen und sind nicht regelgeprüft.

## Einreichungsablauf
1. Produktionsserver mit OAuth und HTTPS bereitstellen.
2. Plugin-Paket und MCP-Konfiguration erstellen.
3. Im OpenAI-Entwicklerportal Plugin hochladen, MCP verbinden und Domain verifizieren.
4. Tools scannen, Findings beheben und Testfälle/Metadaten ergänzen.
5. Review einreichen und Ergebnis abwarten.
6. Erst nach Freigabe bewusst veröffentlichen; Sichtbarkeit/Platzierung ist nicht garantiert.
