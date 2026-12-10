#!/bin/bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
PORT=8766
URL="http://127.0.0.1:$PORT/"
STATE="$HOME/Library/Application Support/AurealisOS"
LOG="$HOME/Library/Logs/aurealis-os-server.log"
mkdir -p "$STATE" "$HOME/Library/Logs"
PYTHON_BIN="$(command -v python3 || true)"
if [ -z "$PYTHON_BIN" ]; then osascript -e 'display alert "Python 3 fehlt" message "Installiere eine Catalina-kompatible Python-3-Version."'; exit 1; fi
if ! curl -fsS "$URL" >/dev/null 2>&1; then nohup "$PYTHON_BIN" -m http.server "$PORT" --bind 127.0.0.1 --directory "$ROOT" >"$LOG" 2>&1 </dev/null & echo $! > "$STATE/server.pid"; fi
READY=0
for _ in $(seq 1 12); do if curl -fsS "$URL" >/dev/null 2>&1; then READY=1; break; fi; sleep 1; done
if [ "$READY" -ne 1 ]; then osascript -e 'display alert "AUREALIS konnte nicht starten" message "Lokaler Dienst ist nicht erreichbar."'; exit 1; fi
if [ -d "/Applications/Google Chrome.app" ]; then open -na "Google Chrome" --args --app="$URL"; elif [ -d "$HOME/Applications/Google Chrome.app" ]; then open -na "$HOME/Applications/Google Chrome.app" --args --app="$URL"; else open "$URL"; fi
echo "AUREALIS läuft in einem eigenen Browserfenster. Fenster schließen = zurück zum macOS-Schreibtisch."
