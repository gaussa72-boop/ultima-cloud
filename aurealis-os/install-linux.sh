#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
PORT=8766
command -v python3 >/dev/null || { echo "Python 3 fehlt."; exit 1; }
cd "$HERE"
if ! (command -v curl >/dev/null && curl -fsS "http://127.0.0.1:$PORT/" >/dev/null 2>&1); then
  nohup python3 -m http.server "$PORT" --bind 127.0.0.1 >/tmp/aurealis-os-server.log 2>&1 &
  sleep 2
fi
xdg-open "http://127.0.0.1:$PORT/" >/dev/null 2>&1 || echo "Öffne http://127.0.0.1:$PORT/ im Browser."
