# AUREALIS OS Copilot Matrix — ChatGPT App bridge

AUREALIS is a proposed ChatGPT app that connects ChatGPT to a permissioned AUREALIS/ULTIMA service. It is designed to expose project knowledge and safe operational tools while keeping the user's Mac and infrastructure under the user's control.

## Current scaffold status

This first version is intentionally **read-only**. It exposes three MCP tools:
- `aurealis_capabilities` — describes available functions.
- `ultima_project_policy` — returns operating constraints.
- `security_boundary` — explains confirmation and safety boundaries.

It does **not** connect to a Mac, execute terminal commands, send email, read private files, modify repositories, deploy services, or access databases. Those features need separate, audited connectors and explicit per-action consent.

## Local development

Python 3.10+ recommended.

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r chatgpt_app/requirements.txt
export AUREALIS_MCP_TOKEN="$(python3 -c 'import secrets; print(secrets.token_urlsafe(48))')"
python chatgpt_app/server.py
```

The MCP endpoint is served over Streamable HTTP. Keep the token in a secret manager; never commit it. The health path is unauthenticated and reveals no sensitive information.

## ChatGPT connection

1. Deploy behind HTTPS on a host you control.
2. Store `AUREALIS_MCP_TOKEN` as a host secret.
3. In a ChatGPT workspace with custom MCP apps enabled, add the remote MCP server URL in the app/developer settings.
4. Configure the bearer credential using the supported authentication flow for that workspace.
5. Test every tool with a non-production account before any public submission.

**Important:** this bearer-token scaffold is a development bridge, not a finished public OAuth integration. For a public ChatGPT App Directory submission, implement the authentication method and review requirements in the current OpenAI Apps SDK submission guidance. Do not expose a shared developer token to end users.

## Product scope

Planned product modules:
- AUREALIS OS Copilot: task planning, explanation, guided workflows.
- ULTIMA Project Matrix: project registry, status, changelog, reports.
- Safe Device Bridge: allowlisted diagnostics and user-confirmed actions only.
- Knowledge Vault: user-selected project documents with retention controls.
- Admin KI modules: isolated roles, audit trail, permission scopes.

## Security requirements before launch

- Per-user OAuth 2.1 authorization; no shared end-user token.
- TLS, short-lived credentials, rotation and revocation.
- Tenant isolation and least-privilege scopes.
- Explicit confirmation for writes, email sends, deployments, software installs and device actions.
- Audit log that excludes secrets and sensitive payloads.
- Data export and deletion workflow; published privacy policy and support contact.
- Rate limits, abuse monitoring, dependency scanning and security review.
- No arbitrary terminal command tool. Device actions must be fixed, allowlisted operations.

## Monetization

OpenAI's current Apps SDK information says app submissions are being accepted, but monetization details are to be announced. Do not promise in-ChatGPT paid subscriptions or revenue share until OpenAI publishes and approves the applicable mechanism. A separate AUREALIS subscription on your own website may be possible subject to law, platform terms, and clear disclosures.

## IP and ownership

This repository is a technical implementation scaffold. It does not establish trademark ownership, patentability, or exclusive rights over generic AI/agent concepts. Keep dated design records, identify third-party dependencies and licenses, and obtain legal advice before making ownership or exclusivity claims.
