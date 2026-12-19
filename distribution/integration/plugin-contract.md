# Shared Plugin Adapter Contract

## Host API
Every host (V2 KI, ULTIMA, or an opted-in webapp) implements the same small interface:

- `listPlugins()` — list compatible catalog entries.
- `getPlugin(pluginId)` — retrieve manifest and release state.
- `invoke(pluginId, action, input, context)` — invoke only declared actions.
- `requestPermission(permission, reason)` — ask the user at the point of need.
- `audit(event)` — record actor, action, timestamp, outcome, and correlation ID without logging secrets.

## Required manifest fields
`id`, `name`, `version`, `status`, `entrypoint`, `capabilities`, `permissions`, `platforms`, `minimumHostVersion`, `integrity`.

## Host UI
Each plugin appears as its own sub-function/card in the V2 KI and as an individually enabled feature in ULTIMA and supported webapps. A host must check compatibility, permissions, and release status before exposing actions.

## Action classes
- Read-only: may run after connection and scope disclosure.
- Reversible write: explicit confirmation and audit record.
- Sensitive / external side effect (send email, publish, deploy, purchase, change account): preview plus explicit confirmation immediately before execution.
- Prohibited: credential harvesting, stealth installation, unrestricted shell execution, financial/crypto transfers.

## Adapter isolation
Plugins run behind a host-controlled API boundary. Do not inject arbitrary scripts into host pages or grant direct database access. Use scoped tokens and per-host grants. A plugin that is unavailable or incompatible must fail closed with a clear message.