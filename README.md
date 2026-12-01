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
