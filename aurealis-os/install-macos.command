#!/bin/bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
PORT=8766
PYTHON_BIN="$(command -v python3 || true)"
if [ -z "$PYTHON_BIN" ]; then echo "Python 3 fehlt."; read -r -p "Enter zum Beenden..."; exit 1; fi
cd "$HERE"
if ! lsof -nP -iTCP:"$PORT" -sTCP:LISTEN >/dev/null 2>&1; then
  nohup "$PYTHON_BIN" -m http.server "$PORT" --bind 127.0.0.1 >"$HOME/Library/Logs/aurealis-os-server.log" 2>&1 </dev/null &
  SERVER_PID=$!
  for _ in 1 2 3 4 5; do
    if curl -fsS "http://127.0.0.1:$PORT/" >/dev/null; then break; fi
    sleep 1
  done
fi
if ! curl -fsS "http://127.0.0.1:$PORT/" >/dev/null; then
  echo "AUREALIS OS konnte auf Port $PORT nicht gestartet werden."
  tail -30 "$HOME/Library/Logs/aurealis-os-server.log" 2>/dev/null || true
  read -r -p "Enter zum Beenden..."
  exit 1
fi
open "http://127.0.0.1:$PORT/"
echo "AUREALIS OS erreichbar unter http://127.0.0.1:$PORT/"
