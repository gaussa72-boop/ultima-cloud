# Release and Installer Policy

1. Build per-platform artifacts in CI from tagged source commits.
2. Run automated tests, dependency/security scans, and a manual release review.
3. Produce SHA-256 checksums and signed release metadata.
4. Publish immutable assets with HTTPS URLs.
5. Update the appropriate catalog entry to `released` only after verifying the asset URL, checksum, platform, architecture, and version.
6. Web users may use the responsive web app/PWA; native packages are separate.
7. macOS packages must be signed/notarized for normal distribution; Windows packages signed where applicable; Linux formats document distribution support; iOS/Android distribution follows platform store/signing rules.
8. The portal may detect OS/browser hints, but must let users override the selection. It must not silently install or run packages.
9. Never ship secrets, API keys, personal tokens, or production credentials in installers.
10. A release is not complete until installation and uninstall are tested on each declared platform.