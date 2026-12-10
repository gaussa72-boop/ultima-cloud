#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
PORT=8766
PYTHON_BIN="$(command -v python3 || true)"
if [ -z "$PYTHON_BIN" ]; then echo "Python 3 fehlt."; exit 1; fi
cd "$ROOT"
if ! command -v curl >/dev/null 2>&1; then echo "curl wird für den Starttest benötigt."; exit 1; fi
if ! (command -v lsof >/dev/null 2>&1 && lsof -nP -iTCP:"$PORT" -sTCP:LISTEN >/dev/null 2>&1); then
  nohup "$PYTHON_BIN" -m http.server "$PORT" --bind 127.0.0.1 >"$HOME/.aurealis-os-server.log" 2>&1 </dev/null &
fi
for i in 1 2 3 4 5 6 7 8 9 10; do
  if curl -fsS "http://127.0.0.1:$PORT/" >/dev/null; then
    if command -v xdg-open >/dev/null 2>&1; then xdg-open "http://127.0.0.1:$PORT/" >/dev/null 2>&1 || true
    elif command -v open >/dev/null 2>&1; then open "http://127.0.0.1:$PORT/" || true; fi
    echo "AUREALIS OS erreichbar unter http://127.0.0.1:$PORT/"
    exit 0
  fi
  sleep 1
done
echo "AUREALIS OS konnte nicht gestartet werden." >&2
exit 1
