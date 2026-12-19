# AUREALIS OS Copilot Matrix — ChatGPT App / Plugin bridge

AUREALIS OS – by Gauß Innovation is a proposed modular assistant and project-operations platform. The ChatGPT distribution is intended to expose focused, permissioned workflows through the Apps SDK and Model Context Protocol (MCP).

## Current scaffold status

This branch contains an intentionally **read-only development scaffold** with three MCP tools:
- `aurealis_capabilities` — describes the prototype's capabilities.
- `ultima_project_policy` — returns conservative project operating constraints.
- `security_boundary` — explains confirmation and safety boundaries.

It does **not** connect to a Mac, execute terminal commands, send email, read private files, modify repositories, deploy services, or access databases.

## Local development

Python 3.10+ recommended.

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r chatgpt_app/requirements.txt
export AUREALIS_MCP_TOKEN="$(python3 -c 'import secrets; print(secrets.token_urlsafe(48))')"
python chatgpt_app/server.py
```

The current sample uses a fixed bearer token only as a temporary development gate. Keep it in a secret manager and never commit it. The health path reveals no sensitive information.

## Public submission blocker — authentication

**Do not submit this current server publicly.** Current OpenAI public remote-MCP submission guidance says API keys, fixed bearer tokens, and nonempty static server headers are not supported for public submissions. Replace the development bearer gate with the supported per-user OAuth configuration before packaging/submission. Include HTTPS authorization and token endpoints and the appropriate client mode; never put client secrets in a submission ZIP.

A stable public HTTPS MCP endpoint, domain verification, current tool scan, required listing URLs, demo recording, release notes, and exactly five positive plus three negative review test cases are also required by current submission guidance.

## ChatGPT connection

For private development, use ChatGPT's custom MCP app connection flow where available. For public distribution, follow the current plugin submission workflow in the OpenAI developer portal. A local endpoint or private tunnel alone does not satisfy public submission hosting requirements.

## Product scope

- AUREALIS OS Copilot: task planning, explanation, guided workflows.
- ULTIMA Project Matrix: project registry, status, changelog, reports.
- Safe Device Bridge: allowlisted diagnostics and user-confirmed actions only.
- Knowledge Vault: user-selected project documents with retention controls.
- Admin KI modules: isolated roles, audit trail, permission scopes.

## Security requirements before launch

- Per-user OAuth; no shared end-user token.
- TLS, short-lived credentials, rotation and revocation.
- Tenant isolation and least-privilege scopes.
- Explicit confirmation for writes, email sends, deployments, software installs and device actions.
- Audit log that excludes secrets and unnecessary personal data.
- Data export and deletion workflow; published privacy policy and support contact.
- Rate limits, abuse monitoring, dependency scanning and security review.
- No arbitrary terminal command tool. Device actions must be fixed, allowlisted operations.

## Licensing and monetization

The selected commercial direction is a versioned software license sold through AUREALIS's own website, with ChatGPT as an additional discovery and workflow channel. Do not promise in-ChatGPT checkout, paid subscriptions, or revenue share: OpenAI's current Apps SDK help says monetization details will be shared in the future. Any external checkout link must be checked against the current Developer Terms and submission guidelines before activation. Do not facilitate money transfers, cryptocurrency transfers, or investment transactions through the ChatGPT app.

## Product and submission documents

- `PRODUCT_BRIEF_DE.md` — product description and OpenAI inquiry draft.
- `PRODUCT_PLAN_DE.md` — product, architecture, go-to-market and roadmap.
- `LICENSING_MODEL_DE.md` — proposed versioned license model.
- `SUBMISSION_CHECKLIST_DE.md` — current public submission blockers and checklist.
- `PRIVACY_POLICY_DRAFT_DE.md` — placeholder only; not ready to publish.

## IP and ownership

This repository is a technical implementation scaffold. It does not establish trademark ownership, patentability, or exclusive rights over generic AI/agent concepts. Keep dated design records, identify third-party dependencies and licenses, and obtain legal advice before making ownership or exclusivity claims.
