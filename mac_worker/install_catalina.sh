#!/bin/bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
APP_DIR="$HOME/Library/Application Support/UltimaMacWorker"
LOG_DIR="$HOME/Library/Logs/UltimaMacWorker"
AGENT_DIR="$HOME/Library/LaunchAgents"
PLIST="$AGENT_DIR/com.ultima.macworker.plist"
PYTHON_BIN="$(command -v python3 || true)"
if [ -z "$PYTHON_BIN" ]; then echo "Python 3 fehlt."; exit 1; fi
if ! "$PYTHON_BIN" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3,9) else 1)'; then echo "Python 3.9 oder neuer wird benötigt."; exit 1; fi
mkdir -p "$APP_DIR" "$LOG_DIR" "$AGENT_DIR"
# Preserve the existing local configuration and database; update only the worker code.
cp "$ROOT/worker.py" "$APP_DIR/worker.py"
if [ ! -f "$APP_DIR/config.json" ]; then cp "$ROOT/config.example.json" "$APP_DIR/config.json"; fi
chmod 700 "$APP_DIR"; chmod 600 "$APP_DIR/config.json"
"$PYTHON_BIN" "$APP_DIR/worker.py" --self-test
cat > "$PLIST" <<PLIST_EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
<key>Label</key><string>com.ultima.macworker</string>
<key>ProgramArguments</key><array><string>$PYTHON_BIN</string><string>$APP_DIR/worker.py</string></array>
<key>WorkingDirectory</key><string>$APP_DIR</string>
<key>RunAtLoad</key><true/>
<key>KeepAlive</key><true/>
<key>StandardOutPath</key><string>$LOG_DIR/launchd.out.log</string>
<key>StandardErrorPath</key><string>$LOG_DIR/launchd.err.log</string>
</dict></plist>
PLIST_EOF
plutil -lint "$PLIST"
launchctl bootout "gui/$(id -u)" "$PLIST" >/dev/null 2>&1 || true
launchctl bootstrap "gui/$(id -u)" "$PLIST"
launchctl kickstart -k "gui/$(id -u)/com.ultima.macworker"
echo "Worker installiert. Dashboard: http://127.0.0.1:8765"
echo "Lokale SQLite-Datenbank und Keychain-Token wurden beibehalten."
