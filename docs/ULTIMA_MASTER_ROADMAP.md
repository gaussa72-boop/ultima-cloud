# ULTIMA Master Roadmap

Status: implementation plan committed to a feature branch; not a claim that the listed features are deployed.
Date: 2026-12-17

## Operating principles
- Preserve existing project identities, designs, AI personalities, data ownership, and explicitly excluded shops.
- Never expose secrets in Git, logs, reports, or chat. Store credentials only in the relevant provider's secret manager.
- Do not resume, replace, migrate, or modify suspended production databases without a separate explicit approval and backup/restore review.
- Use additive, reversible migrations and least-privilege read-only source adapters. Exclude passwords, tokens, payment data, and private message contents from inventory/reporting.
- Keep GitHub as source-code/schema/versioned-documentation storage, not as a high-write production database.
- Do not claim a change is complete until tests, deployment state, and a live health check are verified.

## Verified baseline (2026-12-17)
- Repository: gaussa72-boop/ultima-cloud, default branch main.
- README describes ULTIMA Data Central as a locked scaffold; admin routes remain locked until required secrets are configured.
- README states the Data Central service does not connect to, copy, migrate, or modify production databases.
- README documents a Mac-only local worker and a local AUREALIS Copilot companion with read-only diagnostics.
- README says the two paid central PostgreSQL instances are suspended and the migration has not been applied.
- Render Workspace One inventory includes ULTIMA Central, Data Central, Agent Gateway, Agent Intelligence, Unify API, AUREALIS services, and many independent project sites.
- The Render service inventory is a point-in-time account view, not proof that every service is healthy.

## P0 — Establish a reliable control plane
1. Reconcile the Render service inventory with repository URLs, owners, environments, and current deployment/health states.
2. Keep ULTIMA Data Central locked until ADMIN_EMAIL, ADMIN_PASSWORD_HASH, and SESSION_SECRET are configured securely by the owner.
3. Review the existing additive knowledge-archive migration; validate schema and rollback plan before any database application.
4. Inspect and repair the Unify API and Agent Gateway from source, tests, logs, and health endpoints before changing production.
5. Make the Update Matrix report each change with timestamp, repository, commit, test result, deployment ID/state, and health-check result.

## P1 — Administration and agent architecture
- Add authenticated project/service registry workflows with validation and audit events.
- Provide per-system administrative agents with bounded permissions and separate responsibilities.
- Preserve agent/personality configuration; share only approved metadata through documented APIs.
- Add a central report view for incidents, updates, outstanding work, and deployment verification.

## P1 — Offline-first and local companion
- Preserve the documented Catalina-compatible Mac Worker and its local-only mode.
- Define offline data classes, local encrypted storage, queued writes, idempotency, conflict handling, and visible sync state before implementing sync.
- Keep local diagnostics read-only by default; any future write, shell, file, browser, or email capability requires explicit permission scopes and audit logs.
- Do not add arbitrary shell execution or silently broaden local agent permissions.

## P1 — Security
- Review authentication, session handling, role checks, CORS, security headers, rate limits, audit logging, dependency updates, and secret handling.
- Separate admin, agent, public-site, and shop permissions.
- Use read-only database roles for inventory adapters and only allowlisted fields.
- Never ingest credentials, payment details, or private-message content into central reports.

## P2 — Product and publishing systems
- Improve AUREALIS Shopping AI only after source, checkout, inventory, and pricing rules are tested.
- Preserve shop separation and current exclusions: Lyca, Rothshild, Parfum, Sneaker, and BullRun Apparel are not centrally integrated unless separately authorized.
- Keep Ate Rea, ASTRALIS, Cosmican, CharacterVerse, and science/technology publishing workflows distinct, with draft/review/publish states and separate raw/edited versions.
- Treat Telegram, membership, forum, TXID, and invoice integrations as separate workstreams with security and payment-provider checks.

## Required delivery gates
For each implementation:
1. Identify the exact repository, branch, service, and affected files.
2. Capture current behavior and a rollback point.
3. Make the smallest additive change on a feature branch.
4. Run relevant unit, integration, and security checks.
5. Review the diff and configuration for secrets or destructive operations.
6. Obtain explicit approval for production-impacting infrastructure, database, billing, or credential changes.
7. Deploy only to the intended service/workspace.
8. Verify deployment completion, live health endpoint, and expected behavior.
9. Record commit SHA, deployment ID, test results, and remaining risks in the Update Matrix.

## Not authorized by this roadmap
- Resuming or migrating paused PostgreSQL instances.
- Replacing databases or changing billing plans.
- Rotating or exposing account passwords, API keys, or bot tokens.
- Changing payment processing, executing transactions, or sending customer messages.
- Merging broad changes directly into main without review.
- Removing or consolidating independent brands, sites, or repositories.
