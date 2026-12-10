# AUREALIS Copilot local companion

Cross-platform local companion for macOS, Windows and Linux. Requires Python 3.9+ and only uses the Python standard library.

## Install with auto-start\n- macOS Catalina+: `chmod +x install_macos.sh && ./install_macos.sh`\n- Windows PowerShell: `./install_windows.ps1`\n- Linux systemd user session: `chmod +x install_linux.sh && ./install_linux.sh`\n\n## Start
```bash
python3 copilot_agent/agent.py --self-test
python3 copilot_agent/agent.py
```
On Windows use `py -3 copilot_agent/agent.py`.

The companion binds only to 127.0.0.1:8766. Pair it with the Copilot page by copying the pairing token from `~/.ultima-copilot/config.json` into the page's Pairing field. The token is local-only; do not share it or commit the config file.

## Allowed commands
Only fixed, read-only diagnostics can run: Python version, Git version, Git status in the user's home directory, disk usage and OS version. No arbitrary shell input, no command parameters from the browser, no file deletion, no installations, no email sending, no remote access and no privilege escalation.

## Production roadmap
Additional tools (email drafts, browser research, file preview/organize, code patch preview, app scaffolding and installation) must be implemented as separate permission-scoped adapters. Sending, installing, deleting, restoring, publishing, deploying and modifying protected files require a separate confirmation step and audit record.

## Security
- Loopback binding only; never expose port 8766 publicly.
- Pairing token stored in a local config file with user-only permissions.
- CORS is restricted to the ULTIMA Agent Intelligence origin.
- Local logs record action IDs, not command output or personal file contents.
- This is a starter local companion, not a fully connected AI execution service.
