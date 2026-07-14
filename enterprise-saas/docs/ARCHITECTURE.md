# Architecture

## Tenancy boundary

The initial scale profile uses one PostgreSQL cluster and shared tables. Every business-owned row has a non-null tenant foreign key. HTTP middleware resolves the tenant from an approved subdomain or `X-Tenant` header. View sets scope reads and assign the tenant on writes. PostgreSQL RLS policies are the mandatory final boundary in production. Enterprise tenants can later be routed to dedicated databases through the same repository interfaces.

```mermaid
flowchart TD
  A[React client] --> B[Nginx and TLS]
  B --> C[Django REST API]
  C --> D[Tenant and RBAC policy]
  D --> E[Service layer]
  E --> F[Repositories]
  F --> G[(PostgreSQL plus RLS)]
  E --> H[Celery workers]
  H --> I[(Redis)]
```

## Module boundaries

`core` owns cross-cutting primitives. `tenancy` owns businesses and isolation context. `accounts` owns identity, memberships and RBAC. Business domains—inventory, sales, purchasing, finance, HR, CRM, reporting, notifications and subscriptions—must communicate through application services rather than importing each other's persistence internals.

## Core data relationships

```mermaid
erDiagram
  TENANT ||--o{ MEMBERSHIP : has
  USER ||--o{ MEMBERSHIP : joins
  ROLE ||--o{ MEMBERSHIP : grants
  TENANT ||--o{ ROLE : defines
  TENANT ||--o{ CATEGORY : owns
  CATEGORY ||--o{ PRODUCT : groups
  TENANT ||--o{ PRODUCT : owns
```

## Security baseline

- 15-minute JWT access tokens with rotating refresh tokens.
- Twelve-character minimum passwords, lockout fields, TLS/HSTS, secure cookies and strict headers.
- Tenant-scoped composite unique constraints and indexes.
- Serializer validation blocks cross-tenant relationship injection.
- Structured audit events must be append-only and exclude secrets.
- Object storage uses private buckets, short-lived signed URLs, malware scanning and content-type/signature validation.
- Secrets come from the deployment secret manager, never source control.
