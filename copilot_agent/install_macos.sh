#!/bin/bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
APP="$HOME/.ultima-copilot"
AGENT="$HOME/Library/LaunchAgents"
mkdir -p "$APP" "$AGENT"
PY="$(command -v python3 || true)"
if [ -z "$PY" ] || ! "$PY" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3,9) else 1)'; then
 echo "Python 3.9+ wird benötigt. Installiere Python 3.9+ und starte erneut."; exit 1
fi
cp "$ROOT/agent.py" "$APP/agent.py"
chmod 700 "$APP"; chmod 600 "$APP/agent.py"
"$PY" "$APP/agent.py" --self-test
cat > "$AGENT/com.aurealis.copilot.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>com.aurealis.copilot</string>
<key>ProgramArguments</key><array><string>$PY</string><string>$APP/agent.py</string></array>
<key>RunAtLoad</key><true/><key>KeepAlive</key><true/>
<key>StandardOutPath</key><string>$APP/copilot.out.log</string>
<key>StandardErrorPath</key><string>$APP/copilot.err.log</string>
</dict></plist>
PLIST
launchctl unload "$AGENT/com.aurealis.copilot.plist" >/dev/null 2>&1 || true
launchctl load "$AGENT/com.aurealis.copilot.plist"
echo "Copilot-Agent startet automatisch bei Anmeldung. Lokal: http://127.0.0.1:8766"
echo "Pairing-Token: $APP/config.json"
