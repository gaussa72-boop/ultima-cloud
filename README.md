# ULTIMA Data Central

Private superadmin console for the ULTIMA ecosystem.

## Deployment
- Render web service, Frankfurt, Python 3.11.
- Set these secrets in Render Environment (never commit them):
  - ADMIN_EMAIL = the single superadmin email for gaussa72
  - ADMIN_PASSWORD_HASH = Werkzeug password hash (generate offline; never store the raw password)
  - SESSION_SECRET = at least 32 random bytes
- Until all three values are configured, admin routes remain locked (503).
- Use a dedicated central metadata database only after an explicit cost and workspace review.

## Current safety boundary
This initial service is a locked scaffold. It does not connect to, copy, migrate, or modify any production database. It does not read user profiles yet. Four Render PostgreSQL instances were inventoried separately. Data-source adapters must be implemented per application schema, using dedicated read-only DB roles and only approved fields. Prefer aggregate counts and pseudonymous identifiers; exclude passwords, authentication tokens, payment data, and private message content.

## Planned sources (inventory only)
- adiphenex-central-platform-db
- ultima-membership-core
- ultima-central-platform-db
- aurealis-omnia-mining-db

The names above are an inventory snapshot, not configured live connections.

 
## ULTIMA Master Cloud inventory
- The protected `/cloud` route provides the Render service dashboard after admin credentials are configured.
- `cloud_inventory.json` is a dated inventory snapshot of 96 services across the three connected Render workspaces.
- The dashboard excludes Lyca, Rothshild, Parfum, Sneaker, and BullRun Apparel from central integration, preserving the existing project exceptions.
- Inventory records contain public service/repository URLs and deployment metadata only; no environment variables, credentials, or customer data.
- Refresh the inventory after future Render service changes. Render auto-deploy is enabled for this service.


## ULTIMA Knowledge Archive (Migration 002)

The additive migration `migrations/002_knowledge_archive.sql` prepares a shared archive for Update Matrix events, ULTIMA/AUREALIS/IONOS reports, forum posts/comments, articles, and four daily story drafts (06:00, 12:00, 18:00, 00:00 Europe/Berlin).

- PostgreSQL remains the source of truth for live content and site registry.
- GitHub stores code, schema migrations, and curated versioned exports; it is not used as a high-write database.
- Content starts as `draft` and `private`; publishing requires review.
- Source adapters use stable source IDs and content hashes to prevent duplicates.
- The site registry powers the shared directory; new sites should be registered by an authenticated admin workflow after URL/repository/deployment validation.
- The shared site shell currently lives in `gaussa72-boop/ultima-agent-intelligence/public/` and can be embedded using its hosted script URL. The shell's cookie choice is scoped to the current hostname; consent is not assumed to transfer between domains.

**Deployment blocker:** Workspace One currently has two paid central PostgreSQL instances suspended by the account owner, plus a free membership database expiring 2026-12-13. This migration has not been applied to any live database. Do not use the expiring database for permanent content or silently resume/replace a suspended paid database.


## ULTIMA Mac Worker – Catalina local-only mode

The selected operating mode is **Mac-only**. The paused Render PostgreSQL databases remain paused and are not resumed or migrated.

A Catalina-compatible local worker is provided in `mac_worker/`:
- Python 3.9+ with standard library only
- SQLite database stored under the user's Library/Application Support folder
- Local dashboard at `http://127.0.0.1:8765`
- GitHub read-only metadata sync using a token stored in macOS Keychain
- LaunchAgent installer for per-user startup

The worker indexes only repositories explicitly listed in its local config. It stores repository, branch, commit and safe file-tree metadata; it does not download file contents, secrets, environment variables, customer data, payment data or private messages. See `mac_worker/README.md` before installation.


## AUREALIS Copilot local companion

A cross-platform local companion is provided in `copilot_agent/` for macOS, Windows and Linux (Python 3.9+). It binds only to `127.0.0.1:8766`, uses a local pairing token, and exposes a fixed allowlist of read-only diagnostics. It does not accept arbitrary shell text, run installers, send emails, delete files or access remote accounts. Pairing and setup instructions are in `copilot_agent/README.md`.

The Copilot web console is served from ULTIMA Agent Intelligence at `https://ultima-agent-intelligence.onrender.com/copilot.html`. The console currently provides local-device pairing, safe diagnostics, an editable email draft template and Google search handoff. Full AI generation, file operations, browser automation, email provider connections and app installation remain future permission-scoped adapters; the current UI does not claim those features are connected.
