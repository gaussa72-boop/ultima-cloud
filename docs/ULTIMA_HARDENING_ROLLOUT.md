# ULTIMA hardening and integration plan

This branch is a safe, reviewable implementation increment. It does not activate paid services,
resume suspended databases, expose local ports, migrate production data, or deploy changes.

## 1. Local Mac data plane

- SQLite is the local metadata/control-plane store.
- The existing Mac worker stores repository/branch/commit/file metadata only.
- It does not download repository source files, application databases, customer records,
  credentials, billing records, private messages, or wallet secrets.
- Keep the dashboard bound to 127.0.0.1. Never port-forward it to the public internet.
- GitHub credentials stay in macOS Keychain; never place tokens in config.json or logs.

### Backup / verify / restore

Run from the repository root on the Mac after the worker has been installed:

```bash
python3 mac_worker/backup_restore.py backup
python3 mac_worker/backup_restore.py verify "$HOME/Library/Application Support/UltimaMacWorker/backups/NAME.sqlite3"
python3 mac_worker/backup_restore.py restore "$HOME/Library/Application Support/UltimaMacWorker/backups/NAME.sqlite3"
```

Restore without `--apply` is verification/dry-run only. Only use `--apply` after reviewing the
manifest and ensuring the worker is stopped. A timestamped pre-restore copy is created before
replacement. Backups contain local repository metadata and should remain private.

## 2. Database architecture

Use one local ULTIMA SQLite database for operational metadata, health snapshots, audit history,
and sync checkpoints. Keep each project's operational database authoritative in its own system.
The central catalog must not become a dumping ground for every project's users or transactions.

For each external adapter:
1. Read-only credentials scoped to the minimum required schema/tables.
2. Explicit allowlist of fields and retention period.
3. Timeouts, rate limits, retries with backoff, and idempotent checkpoints.
4. Redaction of tokens, emails, payment data, personal messages, and wallet secrets.
5. Persist only operational status and aggregate metrics centrally by default.
6. Record source timestamp, last successful poll, data age, and adapter error.
7. Test against a fixture or sandbox before enabling a live source.

Do not run the existing Render migration 002 until a current backup, schema diff, target identity,
and explicit production approval are all confirmed. Do not start a suspended paid Postgres instance
without separate explicit approval.

## 3. Management AI and Copilot

The management AI must call a narrow query service, not receive raw database credentials.
Expose allowlisted read-only operations such as:
- project/service inventory and deployment status;
- latest build result and failing job summaries;
- adapter freshness and backup verification status;
- aggregate counts and audit events.

Require authenticated user identity, role checks, query parameterization, row/field allowlists,
rate limits, and audit records. No arbitrary SQL, shell execution, writes, or secrets through chat.
Any write action must be a separate explicit confirmation flow with a preview and audit record.

The Copilot is not considered connected until an end-to-end test proves:
authenticated UI -> gateway -> scoped tool -> real source -> sanitized result -> audit event.
A UI widget or mock response is not evidence of integration.

## 4. Local AUREALIS model

The 2012 Intel MacBook Pro class machine (i7-3615QM, 8 GB RAM, GT 650M 512 MB) is CPU-only
for practical modern inference. Start with a small quantized 1B-class model, not a 7B/13B model.
Use a Catalina-compatible, pinned llama.cpp build only after checking CPU features, memory headroom,
license, checksum, and runtime compatibility. Keep model files local and do not auto-download
multi-gigabyte weights. A model endpoint must bind to 127.0.0.1 and be protected by a local token.
A model is not a working assistant until prompt/response, timeout, memory use, restart, and
offline behavior have been tested on the actual Mac.

## 5. CyberShield integration

The WSGI middleware and deterministic passive scanner are separate capabilities.
For each web service, verify:
- middleware is actually installed in the production entrypoint;
- security headers and method policy are present;
- health and negative tests pass;
- proxy/trusted-host settings are correct;
- logs redact secrets and personal data;
- no false claim of network-wide firewall protection.

Roll out one project at a time, beginning with non-commerce internal services. Do not bulk-edit
all webshops or excluded projects.

## 6. Deployment, build and website verification

For every repository, record repository owner/name, default branch, last commit, workflow run,
failed job/step, deployment target, deployed commit, live health result, and timestamp.
A successful GitHub Pages Actions run proves the workflow completed; it does not by itself prove
the public site is reachable or that every feature works.
The central portal must label stale, unknown, and unverified states distinctly. Do not infer
service status from a static JSON inventory.

## 7. Rollout order

1. Local worker self-test and SQLite backup/restore CI.
2. Install and run on the Mac; verify local health, Keychain, scheduled sync and disk space.
3. Inventory all explicitly approved repositories; metadata-only sync first.
4. Live source adapters, read-only and one by one.
5. Management AI read-only query path and audit tests.
6. Copilot end-to-end test.
7. Local AUREALIS model feasibility and runtime test.
8. CyberShield per-service verification.
9. Invoice app discovery, data classification and isolated integration.
10. Portal reconciliation against live GitHub/Render health and deployment commit.

## Current blockers / non-claims

- This branch has not been merged or deployed.
- The local Mac has not been accessed by this workflow; local install and runtime tests remain pending.
- No production database was started or migrated.
- No project-wide GitHub sync was executed; repository authorization and allowlist need validation.
- No local LLM weights were downloaded or model server started.
- Copilot, CyberShield, invoice app and website integrations remain unverified until their end-to-end
  tests pass.
