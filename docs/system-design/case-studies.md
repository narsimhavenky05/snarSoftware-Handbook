# System design case studies

## URL shortener
API creates unique slug and redirects by slug. SQL unique constraint prevents collisions; cache popular reads, expire policy-driven links, async analytics. Prevent abuse with rate limits and URL policy. Never trust arbitrary redirects in security-sensitive contexts.
## Chat
Client ↔ gateway/WebSocket ↔ message service → durable message store; fan-out via queue; reconnect with cursor and per-conversation order. Use authorization on every conversation, idempotent message identifiers, delivery status, retention and rate limits.
## Inventory / ERP
PO and stock ledger share transaction where possible. Append immutable movements, compute balance or transactional projection, audit who/when/reason. Separate reservations from available quantity. Outbox publishes integration event; consumer deduplicates. Reconcile ledger to physical count.
## Job scheduler
Create job with durable ID, status, deadline and lease. Worker claims with transaction, renews lease, writes completion. Retry transient errors with bounded jitter, dead-letter terminal failures. Unique idempotency key prevents duplicated business effect.
## Search
Ingest source changes asynchronously into index; source DB owns truth. Query filters and ranking, pagination, authorization filters. Track indexing lag, rebuild versioned index and switch alias.
## File storage
Metadata DB + object store, pre-authorized scoped upload, checksum and size checks, scan untrusted content, lifecycle retention, download authorization. Track orphaned objects and reconcile.
## Design practice
For each case draw boundaries, define API and schema, estimate scale, specify SLO, list three failure scenarios, define tests and compare a simpler alternative.
