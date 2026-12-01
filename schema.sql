-- ULTIMA Data Central: aggregate-only catalog schema.
-- Do not copy production user tables into this database.
CREATE TABLE IF NOT EXISTS data_sources (
  id BIGSERIAL PRIMARY KEY,
  source_key TEXT UNIQUE NOT NULL,
  display_name TEXT NOT NULL,
  provider TEXT NOT NULL DEFAULT 'Render PostgreSQL',
  environment TEXT NOT NULL DEFAULT 'production',
  enabled BOOLEAN NOT NULL DEFAULT FALSE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE TABLE IF NOT EXISTS daily_user_metrics (
  id BIGSERIAL PRIMARY KEY,
  source_key TEXT NOT NULL REFERENCES data_sources(source_key),
  metric_date DATE NOT NULL,
  registered_count INTEGER NOT NULL DEFAULT 0 CHECK (registered_count >= 0),
  active_count INTEGER NOT NULL DEFAULT 0 CHECK (active_count >= 0),
  suspended_count INTEGER NOT NULL DEFAULT 0 CHECK (suspended_count >= 0),
  profile_count INTEGER NOT NULL DEFAULT 0 CHECK (profile_count >= 0),
  collected_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE(source_key, metric_date)
);
CREATE TABLE IF NOT EXISTS audit_events (
  id BIGSERIAL PRIMARY KEY,
  actor TEXT NOT NULL,
  action TEXT NOT NULL,
  source_key TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
-- Access to source databases must use dedicated READ ONLY roles.
-- Add row-level access policies before multi-tenant access is enabled.
