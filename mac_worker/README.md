# ULTIMA Mac Worker – macOS Catalina 10.15.8

Local-first companion for the existing ULTIMA Data Central repository. Python 3.9+ and Python standard library only. SQLite is the local database; no Render database is required.

## Features
- Private dashboard bound exclusively to 127.0.0.1:8765.
- Local SQLite inventory of explicitly approved GitHub repositories, branches, recent commits, and file-tree metadata.
- GitHub token retrieved from macOS Keychain (service: ultima-github-token).
- Manual sync button, hourly scheduled sync (configurable), and JSON status endpoint.
- Sync run history and local logs.
- Per-user LaunchAgent startup.

## Install
1. Clone or download this repository on the Intel Mac.
2. Open Terminal and run:
   ```bash
   cd ultima-cloud/mac_worker
   chmod +x install_catalina.sh
   ./install_catalina.sh
   ```
3. Supply a GitHub Fine-grained Personal Access Token with read-only access to the repositories you choose. It is stored in macOS Keychain, never in this repository.
4. Edit ~/Library/Application Support/UltimaMacWorker/config.json. Add only repositories you authorize.
5. Open http://127.0.0.1:8765 and press Synchronisieren.

## Local paths
- SQLite: ~/Library/Application Support/UltimaMacWorker/ultima_local.db
- Config: ~/Library/Application Support/UltimaMacWorker/config.json
- Logs: ~/Library/Logs/UltimaMacWorker/worker.log

## Control
```bash
launchctl list | grep com.ultima.macworker
launchctl unload ~/Library/LaunchAgents/com.ultima.macworker.plist
launchctl load ~/Library/LaunchAgents/com.ultima.macworker.plist
python3 ~/Library/Application\ Support/UltimaMacWorker/worker.py --self-test
```

## Scope and safeguards
The worker stores repository metadata, branch names, commit metadata, and safe file paths/blob IDs only. It does NOT download file contents, environment variables, secrets, customer records, payment data, or private messages. Sensitive-looking file paths and common generated directories are excluded. This is intentionally a safe metadata archive, not a byte-for-byte Git mirror.

The dashboard is local-only. Do not change dashboard_host to 0.0.0.0 or expose port 8765 to the public internet. No Render database is resumed or modified. The existing Render PostgreSQL remains paused.

## Current limitations
- Repositories are synced from the explicit allowlist in config.json, not automatically every repository in the account.
- Large Git trees may be truncated at the configured maximum.
- File content archiving, cross-project data adapters, and automatic backup rotation are not enabled in this first safe foundation.
- The worker requires a compatible Python 3.9+ installation on Catalina and a valid read-only GitHub token.
