#!/bin/sh
set -eu
ROOT="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
APP="$HOME/.ultima-copilot"
UNIT="$HOME/.config/systemd/user"
PY="$(command -v python3 || true)"
if [ -z "$PY" ] || ! "$PY" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3,9) else 1)'; then
 echo "Python 3.9+ wird benötigt."; exit 1
fi
mkdir -p "$APP" "$UNIT"
cp "$ROOT/agent.py" "$APP/agent.py"
chmod 700 "$APP"; chmod 600 "$APP/agent.py"
"$PY" "$APP/agent.py" --self-test
cat > "$UNIT/aurealis-copilot.service" <<UNIT
[Unit]
Description=AUREALIS Copilot local companion
After=network.target
[Service]
ExecStart=$PY $APP/agent.py
Restart=on-failure
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=read-only
[Install]
WantedBy=default.target
UNIT
systemctl --user daemon-reload
systemctl --user enable --now aurealis-copilot.service
echo "Copilot-Agent startet bei Anmeldung. Lokal: http://127.0.0.1:8766"
echo "Pairing-Token: $APP/config.json"
