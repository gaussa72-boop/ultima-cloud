-- ULTIMA Knowledge Archive migration 002
-- Additive only: preserves existing data_sources, daily_user_metrics and audit_events.
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS site_registry (
 id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
 slug TEXT UNIQUE NOT NULL,
 name TEXT NOT NULL,
 origin TEXT NOT NULL CHECK (origin LIKE 'https://%'),
 category TEXT NOT NULL DEFAULT 'project',
 github_repository TEXT,
 render_service_id TEXT,
 is_active BOOLEAN NOT NULL DEFAULT TRUE,
 show_in_directory BOOLEAN NOT NULL DEFAULT TRUE,
 integration_version TEXT,
 created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
 updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS site_registry_directory_idx ON site_registry(is_active,show_in_directory,name);

CREATE TABLE IF NOT EXISTS content_items (
 id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
 source_system TEXT NOT NULL,
 source_id TEXT,
 site_slug TEXT REFERENCES site_registry(slug) ON UPDATE CASCADE ON DELETE SET NULL,
 content_type TEXT NOT NULL CHECK (content_type IN ('update','report','story','forum_post','comment','article','idea','event','document','other')),
 title TEXT NOT NULL,
 body TEXT NOT NULL,
 summary TEXT,
 language TEXT NOT NULL DEFAULT 'de',
 status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft','review','published','archived','rejected')),
 visibility TEXT NOT NULL DEFAULT 'private' CHECK (visibility IN ('private','internal','public')),
 author_type TEXT NOT NULL DEFAULT 'system',
 author_id TEXT,
 tags TEXT[] NOT NULL DEFAULT '{}',
 metadata JSONB NOT NULL DEFAULT '{}',
 content_hash TEXT NOT NULL,
 occurred_at TIMESTAMPTZ,
 created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
 updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
 UNIQUE(source_system,source_id),
 UNIQUE(source_system,content_hash)
);
CREATE INDEX IF NOT EXISTS content_items_type_created_idx ON content_items(content_type,created_at DESC);
CREATE INDEX IF NOT EXISTS content_items_visibility_idx ON content_items(status,visibility);
CREATE INDEX IF NOT EXISTS content_items_tags_idx ON content_items USING GIN(tags);
CREATE INDEX IF NOT EXISTS content_items_fts_idx ON content_items USING GIN(to_tsvector('german',coalesce(title,'')||' '||coalesce(body,'')));

CREATE TABLE IF NOT EXISTS content_sources (
 id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
 source_key TEXT UNIQUE NOT NULL,
 display_name TEXT NOT NULL,
 source_kind TEXT NOT NULL,
 enabled BOOLEAN NOT NULL DEFAULT FALSE,
 endpoint_url TEXT,
 last_cursor TEXT,
 last_success_at TIMESTAMPTZ,
 last_error TEXT,
 config JSONB NOT NULL DEFAULT '{}',
 created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
 updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS content_jobs (
 id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
 job_key TEXT UNIQUE NOT NULL,
 job_type TEXT NOT NULL,
 status TEXT NOT NULL DEFAULT 'queued' CHECK (status IN ('queued','running','succeeded','failed','cancelled')),
 scheduled_for TIMESTAMPTZ,
 started_at TIMESTAMPTZ,
 finished_at TIMESTAMPTZ,
 attempts INTEGER NOT NULL DEFAULT 0,
 input JSONB NOT NULL DEFAULT '{}',
 output JSONB NOT NULL DEFAULT '{}',
 error TEXT,
 created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS content_jobs_queue_idx ON content_jobs(status,scheduled_for);

CREATE TABLE IF NOT EXISTS content_audit_events (
 id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
 actor_type TEXT NOT NULL,
 actor_id TEXT,
 action TEXT NOT NULL,
 resource_type TEXT NOT NULL,
 resource_id TEXT,
 result TEXT NOT NULL DEFAULT 'success',
 details JSONB NOT NULL DEFAULT '{}',
 created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS content_audit_created_idx ON content_audit_events(created_at DESC);

CREATE TABLE IF NOT EXISTS story_schedules (
 id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
 schedule_key TEXT UNIQUE NOT NULL,
 label TEXT NOT NULL,
 cron_expression TEXT NOT NULL,
 timezone TEXT NOT NULL DEFAULT 'Europe/Berlin',
 theme_prompt TEXT NOT NULL,
 target_site_slug TEXT REFERENCES site_registry(slug) ON UPDATE CASCADE ON DELETE SET NULL,
 enabled BOOLEAN NOT NULL DEFAULT TRUE,
 require_review BOOLEAN NOT NULL DEFAULT TRUE,
 created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

INSERT INTO story_schedules(schedule_key,label,cron_expression,timezone,theme_prompt,require_review)
VALUES
 ('story-morning','Morgengeschichte','0 6 * * *','Europe/Berlin','Eine neue Ate-Rea-Geschichte für den Morgen; eigenständige Handlung, poetisch, keine Wiederholung.',TRUE),
 ('story-noon','Mittagsgeschichte','0 12 * * *','Europe/Berlin','Eine neue kurze Ate-Rea-Geschichte für die Mittagsausgabe; eigenständige Handlung.',TRUE),
 ('story-evening','Abendgeschichte','0 18 * * *','Europe/Berlin','Eine neue Ate-Rea-Geschichte für den Abend; erzählerisch und atmosphärisch.',TRUE),
 ('story-night','Nachtgeschichte','0 0 * * *','Europe/Berlin','Eine neue ruhige Nachtgeschichte; eigenständige Handlung, poetisch.',TRUE)
ON CONFLICT(schedule_key) DO NOTHING;
