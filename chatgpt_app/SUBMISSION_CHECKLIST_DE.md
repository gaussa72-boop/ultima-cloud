# ChatGPT App Directory – Einreichungscheckliste für AUREALIS OS

Stand der Recherche: 10. Dezember 2026. Vor Einreichung die aktuellen offiziellen Vorgaben erneut prüfen.

## Produkt und Listing
- [ ] Eindeutiger App-Name und verständliche Kurzbeschreibung.
- [ ] Klare, begrenzte Hauptanwendungsfälle.
- [ ] Wahrheitsgemäße Beschreibung aller Funktionen und Datenzugriffe.
- [ ] Keine Behauptung einer OpenAI-Partnerschaft oder offiziellen Zugehörigkeit.
- [ ] Supportkontakt, FAQ und Fehlerbehandlung vorhanden.
- [ ] App-Icons, Screenshots und UI-Qualität geprüft.

## Technik
- [ ] Öffentlich erreichbarer HTTPS-MCP-Endpunkt.
- [ ] Unterstützte MCP-/Apps-SDK-Version und Toolschemas geprüft.
- [ ] Authentifizierung gemäß aktuellem OpenAI-Verfahren; pro Nutzer autorisiert.
- [ ] Keine gemeinsam genutzten statischen Endnutzer-Tokens.
- [ ] OAuth-Scopes minimal und nachvollziehbar.
- [ ] Tool-Ausgaben stabil, begrenzt und frei von Secrets.
- [ ] Rate Limiting, Timeouts und Fehlerantworten getestet.
- [ ] Chat-native UI und Mobile-/Desktop-Verhalten getestet.
- [ ] Mandantentrennung, Widerruf und Datenlöschung getestet.

## Sicherheit und Datenschutz
- [ ] Vollständige Datenflussübersicht.
- [ ] Datenschutzrichtlinie öffentlich erreichbar und produktbezogen.
- [ ] Nur notwendige Daten erfassen.
- [ ] Speicherfristen und Löschwege dokumentiert.
- [ ] Auftragsverarbeiter und internationale Transfers geprüft.
- [ ] Sicherheitskontakt und Incident Response festgelegt.
- [ ] Keine beliebigen Shell-Befehle oder unbestätigten Schreibaktionen.
- [ ] Kritische Aktionen erfordern Vorschau und ausdrückliche Bestätigung.
- [ ] Keine Finanz-/Krypto-/Investmenttransaktionen über die App.

## Lizenz und Vermarktung
- [ ] Lizenzvertrag und Produktbedingungen rechtlich geprüft.
- [ ] Preise, Steuerbehandlung und Widerrufs-/Rückerstattungsprozess klar.
- [ ] Externe Checkout-Verlinkung anhand aktueller OpenAI-Regeln geprüft.
- [ ] Kein Versprechen über In-App-Monetarisierung ohne offizielle Grundlage.
- [ ] Marken- und Domainprüfung durchgeführt.
- [ ] Drittanbieterbibliotheken und Lizenzpflichten inventarisiert.

## Tests und Einreichung
- [ ] Testfälle und Testkonten vorbereitet.
- [ ] Jede Funktion gegen tatsächliches Verhalten getestet.
- [ ] Keine Demo-Daten, die als echte Nutzerdaten erscheinen.
- [ ] Country availability korrekt.
- [ ] Submission metadata und Datenfreigaben vollständig.
- [ ] Review-Ergebnis dokumentiert.
- [ ] Erst nach Genehmigung als im Verzeichnis veröffentlicht bewerben.

## Blockierende Punkte des aktuellen Prototyps
- [ ] Produktionsfähiger OAuth-/Autorisierungsfluss fehlt.
- [ ] Chat-native UI fehlt.
- [ ] HTTPS-Hosting und Betrieb fehlen.
- [ ] Nutzer- und Mandantenverwaltung fehlt.
- [ ] Datenschutzrichtlinie ist nur ein Platzhalter-Entwurf.
- [ ] End-to-End-, Security- und Accessibility-Tests fehlen.
- [ ] Lizenzportal und Checkout fehlen und sind noch nicht regelgeprüft.
