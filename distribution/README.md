# AUREALIS / ULTIMA Distribution Center

This folder defines the release pipeline for all Gauß Innovation apps and plugins.

## Repository split (target)
- `aurealis-plugins`: released, versioned plugin packages and manifests.
- `aurealis-apps`: released, versioned desktop/mobile/web app packages and manifests.
- `ultima-cloud` (this repository): central catalog, integration contracts, and download portal source.

**Repository creation limitation:** the connected GitHub capability available to this workspace can write files and branches but does not expose a create-repository operation. The two target repositories are therefore specified here but are not claimed to exist yet. Once created, this catalog becomes their source of truth.

## Release states
`draft → tested → approved → released → deprecated`. Only artifacts marked `released` with a verified HTTPS asset URL may appear as downloadable. Drafts and placeholders must never be presented as ready-to-install.

## Integration model
Each plugin has a stable ID, version, capabilities, permission list, supported platforms, health check, and adapter contract. V2 KI, ULTIMA, and each eligible webapp consume the same registry through explicit adapters. Integrations are opt-in per system and must preserve each product's identity and configuration.

## Safety
- Least privilege; no unrestricted terminal access.
- Per-action user approval for sensitive actions (file writes, email sending, deployment, account changes).
- Secrets only in environment/secret stores, never in the catalog or client bundle.
- Signed release manifests and SHA-256 checksums before installation.
- OS detection is advisory only; user confirms the target before downloading/installing.
- No silent installation, privilege escalation, or automatic execution of downloaded packages.
- Platform-specific installers must be code-signed/notarized as applicable.

## Current status
The portal and catalog are source scaffolds. No binary artifacts, signed packages, public release URLs, new repositories, deployments, or app integrations are asserted as complete.