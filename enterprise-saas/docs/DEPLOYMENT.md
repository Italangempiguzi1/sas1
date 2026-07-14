# Deployment guide

Use separate managed PostgreSQL and Redis services in production. Build immutable images in CI, scan them, apply migrations as a one-off release job, then roll out API and worker services. Terminate TLS at the load balancer and enforce wildcard DNS for tenant subdomains.

Backups require daily encrypted snapshots, point-in-time recovery and a monthly restore drill into an isolated account. Keep at least 35 days of database recovery points and versioned object storage. Recovery targets should begin at RPO 15 minutes and RTO 4 hours, then be tightened from measured business requirements.

Collect JSON logs, request IDs, tenant IDs (never tenant secrets), metrics and traces. Alert on error rate, p95 latency, database saturation, queue age, failed payments, failed backups and suspicious authentication activity.
