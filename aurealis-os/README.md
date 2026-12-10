# AUREALIS OS — ULTIMA Intelligence

First local-first, responsive PWA shell for the AUREALIS OS project.

## Current prototype capabilities
- Responsive navigation for desktop, tablet and phone.
- Installable PWA manifest and app-shell service worker.
- Offline cache for the shell after first successful load.
- Browser-local notes and user-added app shortcuts.
- Export and delete local notes.
- Device/network status indicators.
- Developer, Metaverse, Assistant, Apps and Offline sections.

## Important boundaries
This is a web-based operating environment, not a replacement kernel or a full operating system. The assistant screen is a local notes UI, not yet a language model. The Metaverse area is a workspace placeholder, not a 3D engine. External apps open as links; no system shell access is exposed to the browser. Cloud AI, live web search, payments, email and cross-device sync need connectivity.

## Run on macOS Catalina
From this directory:
```bash
chmod +x install-macos.command
./install-macos.command
```
The launcher serves the PWA locally at http://127.0.0.1:8766. Keep the local server running while using it.

## Other devices
Host this folder over HTTPS to install as a PWA on supported desktop browsers and Android. On iPhone/iPad, open the HTTPS site in Safari and use Share → Add to Home Screen. Localhost is only for the Mac itself; use HTTPS hosting for other devices.

## Next engineering phases
1. Add a verified device capability profile and native installers per OS.
2. Add a local model runtime selected after CPU/RAM/GPU/disk diagnosis.
3. Add a permissioned local bridge for approved developer tools; never expose an unauthenticated shell to the web.
4. Add encrypted local storage and explicit backup/export.
5. Connect user-owned projects through a reviewed app registry and authenticated APIs.
6. Add conflict-safe cross-device synchronization and an admin-managed module catalog.
7. Add a real 3D/VR workspace only after selecting the target engine and hardware profile.
