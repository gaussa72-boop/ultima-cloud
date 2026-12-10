# AUREALIS OS – System Design and Implementation Status

## Product direction
AUREALIS OS / ULTIMA Intelligence is a cross-device personal computing environment, not a replacement kernel. On macOS, Windows, and Linux it begins as a locally hosted desktop-style app and installable PWA. Android and iOS use the HTTPS-hosted PWA with platform-specific limitations. Native shells and privileged integration are separate future projects.

## Current working foundation
- Responsive navigation and module surfaces: overview, KI-Zentrale, Workspace, Developer Lab, Metaverse Studio, App Center, local memory, Offline Center, System.
- Browser-based device classification and online/offline indicator.
- Local note storage, export and deletion.
- User-managed HTTPS app registry in browser Local Storage.
- Service worker caches the app shell after an initial successful load.
- macOS launcher starts a loopback-only server on 127.0.0.1:8766 and checks it before opening the browser.

## Explicitly not implemented yet
- No local language model or inference runtime is connected.
- No autonomous background AI agent.
- No direct terminal, filesystem, or OS command access from the web UI.
- No real 3D scene engine or VR runtime is integrated; Metaverse Studio is a module shell.
- No automatic import of all private repos, shops, bots, or websites; integrations require an approved URL and authentication design.
- No cross-device synchronization, cloud identity, encrypted sync, or centralized user-data replication.
- No signed native installer packages. Current macOS/Windows/Linux scripts are local launchers, not full system installers.

## Mac hardware profile – measured by user
- macOS Catalina 10.15.8.
- Intel Core i7-3615QM 2.30 GHz.
- 8 GB RAM; 8 logical CPU threads.
- Intel HD Graphics 4000 and NVIDIA GeForce GT 650M with 512 MB dedicated VRAM.
- Approximately 348 GB free at diagnostic time.

## Hardware strategy
Treat this Intel Mac as a CPU-first small-model workstation, not a GPU supercomputer. Test only small quantized models and compatible local runtimes; Catalina support must be verified before installation. Avoid modern GPU assumptions. No OS upgrade, kernel extensions, driver changes, or privileged installers without explicit consent. Keep any inference API bound to 127.0.0.1. Measure RAM use, swap, thermal behavior, latency, and stability before background operation.

## Delivery phases
1. PWA shell, offline cache, local apps and notes.
2. Reliable macOS launcher/service lifecycle and backups.
3. Validate a compatible local inference runtime and one small model.
4. Add an authenticated localhost bridge with explicit tool permissions; deny shell access by default.
5. Add encrypted local data store and recoverable backups.
6. Build a verified application catalogue and module-specific launch behavior.
7. Add conflict-safe encrypted multi-device synchronization.
8. Add WebGL/Three.js 3D workspace and optional VR capability checks.
9. Package signed native shells only after platform-specific signing and update strategy.

## Security model
- Loopback binding for local services.
- Never put PATs/API keys in PWA Local Storage or static files.
- User-initiated exports and deletions.
- Separate project spaces and credentials for private shops, payment systems, customer data, and unrelated projects.
- No background command execution without explicit approval and visible permission prompts.
