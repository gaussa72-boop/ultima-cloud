# AUREALIS OS – by Gauß Innovation
## Produkt-, Geschäfts- und Markteinführungskonzept

**Dokumentstatus:** Entwicklungs- und Planungsversion, 10. Dezember 2026  
**Produktname:** AUREALIS OS – by Gauß Innovation  
**Vertrieb:** Eigene Website plus Bewerbung für das ChatGPT-App-Verzeichnis  
**Geschäftsmodell:** Lizenzmodell (keine Umsatz- oder Freigabezusage von OpenAI)

## 1. Executive Summary

AUREALIS OS ist eine modulare Assistenz- und Operationsplattform. Sie verbindet spezialisierte KI-Assistenten, Projektwissen, Verwaltungsabläufe und – nach gesonderter Freigabe – ausgewählte externe Werkzeuge. Die ChatGPT-App ist ein Zugangskanal zum Produkt, nicht das gesamte Produkt und nicht Bestandteil von OpenAI.

**Positionierung:** Ein persönlicher und organisatorischer Copilot, der Projektwissen in nachvollziehbare Arbeitsabläufe übersetzt und Aktionen nur innerhalb klarer Berechtigungsgrenzen ausführt.

**Markenauftritt:** AUREALIS OS – by Gauß Innovation. Die Marke muss vor öffentlichem Start auf Verfügbarkeit, Konflikte und Schutzfähigkeit geprüft werden. Der Zusatz „by Gauß Innovation“ ist eine Herkunftsangabe des Entwicklers, keine OpenAI-Partnerschaft.

## 2. Zielgruppen und Anwendungsfälle

### Primäre Zielgruppen
- Selbstständige und Einzelunternehmer mit mehreren Projekten.
- Kleine Teams, die Aufgaben, Status und Dokumentation bündeln möchten.
- Entwickler und technische Betreiber, die sichere Diagnose- und Freigabeabläufe brauchen.
- Nutzer, die mehrere spezialisierte Assistenten statt eines monolithischen Bots verwalten wollen.

### Kernprobleme, die AUREALIS löst
- Projektinformationen liegen über Repositories, Dokumente und Dienste verteilt.
- Status, Zuständigkeiten und nächste Schritte sind schwer nachvollziehbar.
- Wiederkehrende Aufgaben werden manuell erledigt.
- KI-Aktionen benötigen klare Berechtigungen und überprüfbare Protokolle.

### Konkrete Jobs-to-be-done
1. „Zeige mir den Status meiner freigegebenen Projekte und die nächsten offenen Aufgaben.“
2. „Erstelle aus diesen Dokumenten einen Projektbericht.“
3. „Analysiere diesen Fehler und schlage eine sichere Reparatur vor.“
4. „Bereite eine Änderung vor, zeige die Auswirkungen und warte vor dem Schreiben auf meine Bestätigung.“
5. „Führe eine erlaubte, eng begrenzte Diagnose aus und dokumentiere das Ergebnis.“

## 3. Produktmodule

| Modul | Kernnutzen | Markteinführungsstufe |
|---|---|---|
| AUREALIS Copilot | Gesprächsbasierte Assistenz und Aufgabenplanung | MVP |
| ULTIMA Project Matrix | Projektregister, Status, Berichte, Änderungsverlauf | MVP |
| Knowledge Vault | Vom Nutzer ausgewählte Projektunterlagen | Phase 2 |
| Admin KI Matrix | Rollengetrennte Verwaltungsassistenten | Phase 2 |
| Safe Device Bridge | Freigegebene lokale Diagnosen und begrenzte Aktionen | Phase 3 |
| Audit & Permission Center | Nutzerrechte, Einwilligungen, Aktionsprotokoll | MVP-Sicherheitsbasis |
| Web Console | Lizenz, Konto, Projektverwaltung und Hilfe | MVP |

Die vorhandenen Namen und Rollen der spezialisierten KI-Systeme können als Module geführt werden. Jede KI erhält einen festgelegten Zweck, zulässige Datenquellen, Berechtigungen und eine eigene Versionshistorie. Die App darf keine nicht vorhandenen Fähigkeiten behaupten.

## 4. Produktumfang: MVP und Nicht-Ziele

### MVP – zuerst veröffentlichungsfähig machen
- ChatGPT-kompatibler MCP-Server mit klar dokumentierten Tools.
- Read-only Projektübersicht und Statusinformationen.
- Sichere Verbindung mit Nutzeranmeldung und individueller Autorisierung.
- Einwilligungs- und Berechtigungsübersicht.
- Audit-Metadaten ohne Tokens oder vertrauliche Nutzdaten.
- Fehlerbehandlung, Rate Limits, Support- und Datenschutzseiten.
- Webportal mit Lizenzaktivierung, Download/Verbindungsanleitung und Kontoverwaltung.

### Ausdrücklich nicht im MVP
- Beliebige Terminalbefehle oder uneingeschränkte Fernsteuerung.
- Automatisches Senden von E-Mails oder Nachrichten ohne Vorschau und Bestätigung.
- Unbeaufsichtigte Deployments, Löschungen oder Datenbankmigrationen.
- Zahlungs-, Krypto-, Investment- oder Geldtransferfunktionen innerhalb der ChatGPT-App.
- Zugriff auf private Daten, die der Nutzer nicht ausdrücklich verbunden hat.

## 5. Architektur

### Komponenten
1. **ChatGPT App / Apps SDK UI:** Chat-native Oberfläche und Tool-Aufrufe.
2. **MCP API Gateway:** versionierte, dokumentierte Tools; Authentifizierung und Autorisierung.
3. **AUREALIS Core:** Rollen, Planung, Richtlinien und Workflow-Orchestrierung.
4. **ULTIMA Project Service:** Projektregister, Status und Reports.
5. **Connector Layer:** getrennte Adapter für GitHub, lokale Bridge und weitere Dienste.
6. **License Service:** Lizenzstatus und Produktversionen auf der eigenen Website.
7. **Audit Service:** Protokolliert wer welche Aktion wann angefragt, bestätigt und ausgeführt hat.
8. **Admin Console:** Nutzer, Rollen, Lizenzen, Support und Systemstatus.

### Sicherheitsprinzipien
- OAuth 2.1 / die jeweils aktuelle von OpenAI unterstützte MCP-Authentifizierung; keine gemeinsamen statischen Endnutzer-Tokens.
- TLS, kurzlebige Tokens, Rotation und Widerruf.
- Least Privilege, Mandantentrennung und getrennte Umgebungen.
- Read-only standardmäßig; Schreibaktionen nur über eigene eng begrenzte Tools.
- Vor jeder kritischen Aktion: Vorschau, Auswirkungen, ausdrückliche Bestätigung.
- Kein beliebiges Shell-Tool. Lokale Gerätebridge führt nur feste, geprüfte Aktionen aus.
- Secrets nie in Logs, Chat-Antworten, Repositories oder Diagnoseausgaben.
- Export, Löschung und Trennung von Nutzerdaten.

## 6. Lizenz- und Geschäftsmodell

Der gewünschte Ansatz ist eine **Softwarelizenz**, nicht ein ChatGPT-internes Abo. Empfohlen wird ein klar abgegrenztes Lizenzrecht für eine Produktversion mit optionalem Wartungs-/Upgradevertrag. „Lebenslang“ sollte nicht versprochen werden, solange Hosting-, Modell-, Support- und Sicherheitskosten nicht dauerhaft finanziert sind.

### Vorgeschlagene Lizenzstufen – Preise erst nach Kostenvalidierung festlegen

| Lizenz | Zielgruppe | Umfang |
|---|---|---|
| Personal | Einzelperson | Ein persönlicher Account, Basis-Copilot, begrenzte Projekte |
| Professional | Power-User / Selbstständige | Mehr Projekte, erweiterte Matrix, zusätzliche Integrationen |
| Team | Kleine Teams | Mehrere Nutzer, Rollen und gemeinsame Projekte |
| Business | Organisationen | Admin-Funktionen, Mandantenverwaltung, Audit und Supportoptionen |

### Lizenzregeln
- Einmaliger Kauf einer klar benannten Hauptversion.
- Nutzungsrecht für die vereinbarte Anzahl von Personen/Organisationen.
- Sicherheitsupdates für einen transparent angegebenen Zeitraum.
- Major-Upgrades entweder als separate Lizenz oder über optionalen Wartungsvertrag.
- Keine Übertragung, Unterlizenzierung oder Weitergabe, soweit nicht ausdrücklich eingeräumt.
- Lizenzaktivierung über das eigene Konto; Offline-Kulanzverfahren für Ausfälle.
- Kündigungs-/Widerrufs-, Gewährleistungs- und Verbraucherrechte nach anwendbarem Recht beachten.

### Preisfindung
Vor Festlegung eines Europreises: Hostingkosten pro aktivem Nutzer, Modellkosten, Supportaufwand, Zahlungsgebühren, Steuern, Rückerstattungen und Sicherheitswartung messen. Preise nicht auf Basis eines angenommenen OpenAI-Revenue-Share kalkulieren.

**Wichtig für ChatGPT:** OpenAI nennt Monetarisierung weiterhin als Bereich, zu dem weitere Details folgen sollen. Die App darf nicht als intern kostenpflichtig oder von OpenAI abgerechnet dargestellt werden. Ein externer Lizenzkauf darf erst nach Prüfung der aktuellen Submission Guidelines und Developer Terms eingebaut oder beworben werden. Keine Käufe digitaler Lizenzen über die ChatGPT-App als bereits genehmigt voraussetzen.

## 7. Vertriebskanäle

### A. Eigene Website
- Produktseite, Funktionen, Screenshots und Demo.
- Lizenzvergleich und klare Systemanforderungen.
- Konto, Lizenzschlüssel, Aktivierung und Support.
- Datenschutz, AGB/Lizenzbedingungen, Widerrufsinformationen und Impressum.
- Checkout nur nach Prüfung der einschlägigen Plattformregeln und Verbraucherpflichten.
- Dokumentierte Rückerstattungs- und Supportprozesse.

### B. ChatGPT App Directory
- Kostenlose App-Verbindung als Einstieg, soweit mit OpenAI-Regeln vereinbar.
- Fokus auf ein bis drei sehr gute Anwendungsfälle statt Funktionsüberladung.
- App-Listing mit wahrheitsgemäßer Funktionsbeschreibung, Datenkategorien, Support und Privacy Policy.
- Kein Eindruck einer offiziellen OpenAI-App oder Partnerschaft.
- Lizenzinformationen und externe Verlinkungen nur im Umfang der aktuellen Regeln und Freigabe.
- Kein Versprechen einer Veröffentlichung, Platzierung oder Reichweite.

## 8. Go-to-Market

### Stufe 0 – Grundlagen
- Marken- und Domainprüfung.
- Rechte an Code, Assets, Namen und Drittanbieterbibliotheken dokumentieren.
- Zielgruppe und MVP-Funktionen festlegen.
- Produktverantwortlichen, Supportkontakt und Datenschutzverantwortung benennen.

### Stufe 1 – Funktionsfähiger privater Prototyp
- MCP-Tools und UI implementieren.
- OAuth und Tenant Isolation.
- Testumgebung und Testkonten.
- Keine produktiven Nutzerdaten und keine unbestätigten Schreibaktionen.

### Stufe 2 – Geschlossene Beta
- 5–10 freiwillige Testnutzer.
- Nutzungsfälle, Fehlerraten, Verständlichkeit und Sicherheitsereignisse erfassen.
- Feedback mit Einwilligung sammeln.
- Kritische Fehler vor Veröffentlichung schließen.

### Stufe 3 – Eigene Website
- Lizenzportal, Hilfecenter, rechtliche Pflichtseiten und Support.
- Lizenzaktivierung und Updates.
- Kosten- und Supportmodell testen.

### Stufe 4 – ChatGPT Einreichung
- Submission Guidelines zum Einreichungszeitpunkt erneut prüfen.
- Datenschutzrichtlinie und Endnutzerinformationen finalisieren.
- Authentifizierung und Tool-Verhalten demonstrieren.
- Tests, Länder-/Verfügbarkeitsangaben und Metadaten einreichen.
- Review-Ergebnis abwarten; keine Veröffentlichung vor Genehmigung behaupten.

### Stufe 5 – Skalierung
- Release- und Sicherheitsprozess.
- Nutzerfeedback, Supportmetriken und Kosten beobachten.
- Neue Module nur mit klarer Berechtigung und dokumentiertem Nutzen ergänzen.

## 9. Kennzahlen

- Aktivierungsquote (Verbindung und erster erfolgreicher Workflow).
- Wöchentliche aktive Nutzer.
- Erfolgreiche Tool-Aufrufe / Fehlerquote.
- Zeit bis zum ersten nützlichen Ergebnis.
- Anteil der Aufgaben, die Nutzer nach Vorschau bestätigen.
- Supportfälle pro 100 Nutzer.
- Kosten pro aktivem Nutzer.
- Lizenzverlängerung / Upgradequote, sofern angeboten.
- Sicherheitsvorfälle und Widerrufsdauer.

## 10. Hauptrisiken und Gegenmaßnahmen

| Risiko | Gegenmaßnahme |
|---|---|
| OpenAI lehnt App ab | Enger MVP, klare Nutzenfälle, Submission-Checkliste |
| Unklare Monetarisierungsregeln | Lizenzvertrieb nicht an ChatGPT-internen Checkout koppeln; Regeln vor Launch prüfen |
| Mac-Fernzugriff wird missbraucht | Keine beliebigen Befehle; lokale Freigabe, Allowlist, Audit |
| Token-Leak / 401 | OAuth, Keychain/Secret Manager, Rotation, Health Checks |
| Datenvermischung | Tenant Isolation, Zugriffstests, getrennte Datenräume |
| Einmalerlös deckt laufende Kosten nicht | Versionierte Lizenz plus optionale Wartung; Kosten vor Preisfestlegung kalkulieren |
| Marken-/IP-Konflikte | Markenrecherche, Rechtekette und Lizenzinventar |

## 11. Definition of Done für einen öffentlichen Launch

- [ ] Authentifizierung und OAuth-Flow sicher implementiert und getestet.
- [ ] Kein gemeinsames statisches Bearer-Geheimnis für Endnutzer.
- [ ] Mandantentrennung mit automatisierten Tests nachgewiesen.
- [ ] Alle Tools dokumentiert; Berechtigungen minimal.
- [ ] Schreibaktionen mit Bestätigungsdialog und Audit.
- [ ] Kein unbeschränktes Terminal, keine verbotenen Finanztransaktionen.
- [ ] Datenschutzrichtlinie mit echten Datenflüssen und Kontaktangaben final.
- [ ] Nutzungs-/Lizenzbedingungen und Supportprozess final.
- [ ] Sicherheits-, Last- und Fehlerbehandlungstests bestanden.
- [ ] Externe Zahlungswege anhand aktueller OpenAI-Regeln und lokaler Rechtslage geprüft.
- [ ] App-Einreichung vollständig; OpenAI-Entscheidung erhalten.
- [ ] Veröffentlichung und Betrieb tatsächlich verifiziert.

## 12. Aktueller Status

Der bestehende Branch enthält einen frühen read-only MCP-Prototyp und Entwurfsdokumente. Dieser Plan beschreibt das Zielprodukt; er ist keine Bestätigung, dass OAuth, UI, Lizenzserver, Website, Datenschutzkonformität, App-Review oder Veröffentlichung bereits umgesetzt sind.
