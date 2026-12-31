-- ULTIMA Character AI Registry — draft migration 003
-- PREPARATION ONLY: do not apply to a live/paused database without explicit approval.
-- The local MacBook implementation may use SQLite with equivalent constraints first.

CREATE TABLE IF NOT EXISTS character_personas (
  id UUID PRIMARY KEY,
  owner_key TEXT NOT NULL,
  slug TEXT NOT NULL,
  display_name TEXT NOT NULL,
  origin_app TEXT NOT NULL CHECK (origin_app IN ('characterverse','aurealis-mobile','ultima-agent-intelligence')),
  lore_version TEXT,
  personality JSONB NOT NULL DEFAULT '{}'::jsonb,
  system_prompt TEXT NOT NULL,
  voice JSONB NOT NULL DEFAULT '{}'::jsonb,
  avatar JSONB NOT NULL DEFAULT '{}'::jsonb,
  model_route JSONB NOT NULL DEFAULT '{}'::jsonb,
  capabilities JSONB NOT NULL DEFAULT '[]'::jsonb,
  permissions JSONB NOT NULL DEFAULT '{}'::jsonb,
  status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft','active','archived')),
  version INTEGER NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (owner_key, slug)
);

CREATE INDEX IF NOT EXISTS idx_character_personas_owner_status
  ON character_personas (owner_key, status);

CREATE TABLE IF NOT EXISTS character_persona_events (
  event_id BIGSERIAL PRIMARY KEY,
  persona_id UUID NOT NULL REFERENCES character_personas(id),
  owner_key TEXT NOT NULL,
  actor_app TEXT NOT NULL,
  action TEXT NOT NULL CHECK (action IN ('created','updated','activated','archived','sync_conflict')),
  version INTEGER NOT NULL,
  occurred_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  metadata JSONB NOT NULL DEFAULT '{}'::jsonb
);

-- No conversation text, credentials, API keys, payment data or raw media stored here.
-- Enforce owner scope in the API and add database RLS before any multi-tenant use.
