# AUREALIS OS — ULTIMA Intelligence

AUREALIS OS is a cross-device, local-first computing environment, initially delivered as a responsive web app/PWA. It is not a replacement kernel.

## Current foundation
- Responsive desktop/tablet/mobile module navigation.
- Overview, KI-Zentrale, Workspace, Developer Lab, Metaverse Studio, App Center, local memory, Offline Center and System modules.
- Browser device and online/offline indicators.
- Local notes with export and deletion.
- Local user-managed HTTPS program registry.
- Service worker caches the app shell after the first successful load.
- macOS local launcher verifies the loopback server before opening the app.

## Run on macOS Catalina
```bash
cd ~/ultima-cloud
git pull
cd aurealis-os
chmod +x install-macos.command
./install-macos.command
```
Local URL: http://127.0.0.1:8766

## Install on mobile
After the folder is hosted over HTTPS:
- Android: open in a supported browser and choose Install app / Add to Home Screen.
- iPhone/iPad: open in Safari and choose Share → Add to Home Screen.
The local Mac URL is not accessible to other devices.

## Limitations – stated plainly
No language model is connected yet. KI-Zentrale currently saves prompts as local notes; it does not answer them. Metaverse Studio is a design/workspace stub, not a 3D engine. There is no browser-to-terminal privilege, no background AI agent, no encrypted cloud sync, and no signed native installer package yet.

## Mac model strategy
The tested Mac has Catalina 10.15.8, Intel i7-3615QM, 8 GB RAM, and GT 650M 512 MB. Start CPU-only with a small quantized model after verifying a Catalina-compatible runtime. Do not expect large models or GPU inference.

See [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md), [LOCAL_AI_PLAN.md](LOCAL_AI_PLAN.md), and [DEVICE_SUPPORT.md](DEVICE_SUPPORT.md).


## Desktop launcher behavior
- macOS: run ./install-macos.command. It starts the local server on 127.0.0.1:8766 and opens a separate Chrome app window when Google Chrome is installed; otherwise it opens the default browser. Close that app window to return to the normal macOS desktop.
- Windows: run install-windows.ps1. It opens an Edge app window when Edge is available.
- Linux: run install-linux.sh. It uses Chromium app mode when available.
- These are launch scripts around a local web app, not signed native installers. The local HTTP server currently stays in the background after closing the app window. A packaged native launcher with full start/stop lifecycle is still a later milestone.

## Galactic Matrix workspace
The interface now includes a cosmic starfield / singularity visual theme, grouped program navigation, desktop-style module tabs, a contextual chat panel, and an ULTIMA Update Matrix planning view. The chat panel currently stores messages locally; it is not connected to a live AI model. The Update Matrix view is a planning shell and does not fetch or install updates yet.

## Render integrations
Render inventory currently shows three distinct workspaces and 97 services in total. The service-to-repository mapping and design approval status must be audited before changing individual websites. Brand-specific/excluded storefronts remain isolated.
