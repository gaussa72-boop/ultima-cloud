# MacBook Pro 2012 — ULTIMA Local Data & App Host Plan

Status: preparation/runbook only. No changes have been made to macOS, firewall, router, DNS, Render, or databases.

## Known hardware
- MacBook Pro 2012, Intel Core i7-3615QM 2.30 GHz
- 8 logical CPUs, 8 GB RAM
- Intel HD Graphics 4000 + NVIDIA GeForce GT 650M (512 MB VRAM)
- 477 GB storage, approximately 348 GB free (reported)
- macOS Catalina 10.15.8 (Build 19H2036)

## Recommended responsibilities
- Local SQLite database for persona registry/cache, audit metadata and job queue.
- Existing ULTIMA Mac Worker for GitHub repository/branch/commit metadata.
- Local development and test runner for Node/Python web apps.
- Private backup/export scheduler and restore verification.
- Optional lightweight reverse proxy only after access-control design and explicit approval.
- Local monitoring dashboard and service health checks.

## Resource limits
8 GB RAM and a 2012 Intel CPU are suitable for lightweight services and development, not a high-throughput production database or modern large local LLM. The 512 MB NVIDIA GPU is not a practical CUDA/modern AI accelerator. Avoid promising DGX/Supercomputer performance. Prefer CPU-light services, SQLite, small queues and remote model APIs with keys kept server-side.

## Existing local-only ULTIMA worker
The repository already documents a Catalina-compatible Python 3.9+ worker using standard library only, SQLite under Application Support and a dashboard bound to `127.0.0.1:8765`. Keep it local-only. The Copilot companion is documented on `127.0.0.1:8766`; do not expose either port directly to the internet.

## Proposed staged architecture
1. **Inventory:** confirm macOS build, disk health, FileVault, available ports, current worker version, backup destination and uptime expectations.
2. **Local registry:** add a versioned SQLite schema and API bound to loopback; test migrations and backup/restore.
3. **App adapters:** CharacterVerse, AUREALIS Mobile and ULTIMA Agent Intelligence call the registry through authenticated adapters.
4. **Private connectivity:** only if needed, evaluate a private authenticated tunnel/VPN with owner-only identity, TLS, rate limits and audit logs. No router port-forwarding or public unauthenticated service.
5. **Production decision:** assess uptime, power/network reliability, recovery and security before relying on the Mac as a public host.

## "Render host" distinction
A Mac can host compatible Node/Python services locally, but it does not become Render. A public deployment would require a separately designed secure network path and operational controls. Keep existing Render services as-is; do not attempt to bypass billing suspensions with another account. Do not resume or migrate paused Render databases.

## Safety and operations
- Never commit secrets; use macOS Keychain or protected environment files.
- Keep admin access owner-only; no shared public registration.
- Use least-privilege app credentials and separate service identities.
- Back up SQLite with a consistent backup method; test restore before production use.
- Log metadata and errors, not private prompts or conversation bodies unless separately approved.
- No unattended deployments, destructive migrations, shell execution or external actions without explicit approval.

## Not yet known / required before installation
Exact disk health/S.M.A.R.T. state, battery condition, free disk recheck, backup destination, network upload speed, router/VPN capability, and whether the Mac can remain powered on continuously. Do not install or change system configuration until these are checked.
