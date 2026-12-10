#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
PORT=8766
URL="http://127.0.0.1:$PORT/"
PYTHON_BIN="$(command -v python3 || true)"
[ -n "$PYTHON_BIN" ] || { echo "Python 3 fehlt."; exit 1; }
if ! curl -fsS "$URL" >/dev/null 2>&1; then nohup "$PYTHON_BIN" -m http.server "$PORT" --bind 127.0.0.1 --directory "$ROOT" >"$HOME/.aurealis-os-server.log" 2>&1 </dev/null & fi
for i in {1..12}; do
  if curl -fsS "$URL" >/dev/null 2>&1; then
    if command -v chromium >/dev/null 2>&1; then chromium --app="$URL" >/dev/null 2>&1 &
    elif command -v chromium-browser >/dev/null 2>&1; then chromium-browser --app="$URL" >/dev/null 2>&1 &
    elif command -v google-chrome >/dev/null 2>&1; then google-chrome --app="$URL" >/dev/null 2>&1 &
    elif command -v xdg-open >/dev/null 2>&1; then xdg-open "$URL" >/dev/null 2>&1 & fi
    echo "AUREALIS gestartet. App-Fenster schließen = zurück zum Desktop."; exit 0
  fi
  sleep 1
done
echo "AUREALIS konnte nicht gestartet werden." >&2; exit 1
