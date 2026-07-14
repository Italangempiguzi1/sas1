# Enterprise Multi-Tenant Business Platform

Production-oriented foundation for a modular SaaS ERP built with Django REST Framework, PostgreSQL, Redis, Celery, React, TypeScript and Docker.

## Quick start

1. Copy `.env.example` to `.env` and replace every development secret.
2. Run `docker compose up --build`.
3. Open the API at `http://localhost:8000/api/v1/` and the web app at `http://localhost:5173`.
4. API documentation is available at `/api/schema/swagger-ui/`.

The first implementation milestone includes tenant isolation, tenant registration, JWT authentication, configurable roles, audit foundations, inventory entities, health checks, a responsive application shell, CI, and deployment configuration. See `docs/ARCHITECTURE.md` and `docs/ROADMAP.md`.

## Important production rule

Application filtering and PostgreSQL Row-Level Security are both required. Never query a tenant-owned model through an unscoped manager. Background tasks must receive a tenant UUID and establish tenant context before accessing data.
