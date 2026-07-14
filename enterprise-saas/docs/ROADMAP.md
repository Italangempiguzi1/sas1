# Delivery roadmap

1. **Foundation (included):** tenancy, identity, RBAC foundation, API conventions, inventory slice, dashboard shell, containers and CI.
2. **Identity hardening:** email verification, password reset, MFA, device sessions, refresh-token revocation, lockout service and complete permission matrix.
3. **Commerce:** customer, supplier, product variants, warehouses, immutable stock ledger, purchasing, POS, invoices, returns, tax and payment allocation.
4. **Finance:** chart of accounts, double-entry ledger, journals, trial balance, P&L, balance sheet, period closing and audit controls.
5. **People and CRM:** employees, attendance, leave, payroll adapters, opportunities, tasks and follow-ups.
6. **Platform:** plans, metering, billing, notifications, file service, exports, super-admin control plane and tenant lifecycle.
7. **Scale and assurance:** RLS migration, partitioning, read replicas, observability, backup drills, E2E/load/security testing and disaster recovery exercises.

Each milestone requires migrations, unit/API tests, authorization tests, OpenAPI updates, threat-model review, operational dashboards and rollback instructions before release.
