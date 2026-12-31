# Astralis Character AI Platform — API Contract (Draft v1)

Status: preparation only. No live cross-site connection is claimed.

## Purpose
One owner-controlled character registry shared by:
1. ATE REA CharacterVerse (character creation, lore and gallery)
2. AUREALIS AI Mobile / Jaufrey (conversation, voice and avatar presentation)
3. ULTIMA Agent Intelligence (central AI workspace and character builder)

ULTIMA Data Central / `ultima-cloud` is the proposed registry API and persistence layer. The MacBook Pro is the planned local-only data host until a separately approved private networking path is configured.

## Canonical character record
Each character is a versioned profile, not automatically a separate model instance:
- `id`, `owner_id`, `name`, `slug`, `origin`, `lore_version`
- `personality`: traits, values, motivations, temperament, boundaries
- `system_prompt`: complete versioned system instructions
- `voice`: provider, voice_id, language, rate, pitch, style
- `avatar`: asset reference, visual description, palette, animation preset
- `model`: provider, model_id, temperature and output limits (no credentials)
- `capabilities`: explicit allowlist
- `permissions`: owner approval required for external/device actions
- `status`: draft, active, archived
- `version`, `created_at`, `updated_at`

## Proposed endpoints
- `GET /api/v1/personas` — list the authenticated owner's profiles
- `POST /api/v1/personas` — validate and save a new draft/profile
- `GET /api/v1/personas/{id}` — fetch one owned profile
- `PUT /api/v1/personas/{id}` — update with version check
- `POST /api/v1/personas/{id}/activate` — activate after owner approval
- `POST /api/v1/personas/{id}/archive` — archive without deleting history
- `GET /api/v1/health` — non-sensitive health status

## Security contract
- All writes require owner authentication and CSRF protection for cookie sessions.
- Service-to-service calls use distinct per-app credentials, stored in the host keychain/secret store, never in Git.
- Each service is allowlisted by app identity; a profile is scoped to the single owner.
- No anonymous public profile creation, public browsing, or cross-owner reads.
- Never store API keys, passwords, session cookies, payment data or raw device secrets in persona records.
- Character prompts are untrusted content: validate schema, cap size, escape UI output, and do not let a prompt override platform safety, owner permissions or server policy.
- Device, network, financial, deployment and external side effects remain approval-gated.
- Keep an append-only audit event for create/update/activate/archive, recording actor, app, profile ID, version and timestamp, not private conversation text.

## Synchronisation and conflict handling
- Registry is the canonical source; each site keeps a cache only.
- Every write includes `expected_version`; return 409 on stale updates.
- Use stable UUIDs and idempotency keys.
- Offline changes stay in a local pending queue and sync only after authenticated connectivity returns.
- Preserve source lore separately from generated prompts. Do not silently overwrite canon.

## Model execution
A profile can select a configured model route, but it does not create an independent model instance. Separate models, fine-tuning, memory stores or isolated compute must be provisioned and tested separately. Never expose provider credentials to browsers.

## Acceptance checks before enabling
1. Authenticated owner can create, list, edit and archive a profile.
2. CharacterVerse-created profile appears in AUREALIS and ULTIMA after sync.
3. Prompt, avatar and voice selections round-trip without loss.
4. Unauthenticated and cross-owner requests are denied.
5. Version conflicts, duplicate retries and offline queue recovery are tested.
6. No service is made public until TLS, access controls, backups and restore tests pass.

This contract is a design document, not a deployed API.
