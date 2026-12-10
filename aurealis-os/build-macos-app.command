#!/bin/bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
OUT="$HOME/Applications/AUREALIS OS.app"
mkdir -p "$HOME/Applications"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
cat > "$TMP/AUREALIS Launcher.applescript" <<APPLESCRIPT
on run
  set commandPath to "$ROOT/install-macos.command"
  try
    do shell script "chmod +x " & quoted form of commandPath & " && " & quoted form of commandPath
  on error errorMessage number errorNumber
    display alert "AUREALIS OS konnte nicht gestartet werden" message errorMessage
  end try
end run
APPLESCRIPT
/usr/bin/osacompile -o "$OUT" "$TMP/AUREALIS Launcher.applescript"
echo "AUREALIS OS.app erstellt: $OUT"
echo "Die App startet das lokale Web-Interface. Schließen des App-Fensters führt zum normalen macOS-Desktop."
