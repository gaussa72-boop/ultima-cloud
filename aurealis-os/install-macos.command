#!/bin/bash
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
PORT=8766
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 fehlt. Bitte Python 3 installieren."
  read -r -p "Enter zum Beenden..."
  exit 1
fi
cd "$HERE"
if lsof -nP -iTCP:$PORT -sTCP:LISTEN >/dev/null 2>&1; then
  echo "AUREALIS OS läuft bereits auf Port $PORT."
else
  nohup python3 -m http.server "$PORT" --bind 127.0.0.1 >/tmp/aurealis-os-server.log 2>&1 &
  sleep 2
fi
open "http://127.0.0.1:$PORT/"
echo "AUREALIS OS geöffnet. Dieses Fenster kann geschlossen werden."
