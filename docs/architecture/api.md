# API architecture and contracts

## Contract
Use explicit resources, request validation, response schemas and stable errors. Example: POST /purchase-orders/{id}/receipts creates receipt; GET /purchase-orders/{id} retrieves state. Return 201 on creation; 400 for malformed request; 401 authentication; 403 not permitted; 409 state conflict; 429 rate limit. Avoid leaking resources through inconsistent errors.
## Reliable operations
Set deadline and retry budget. Use an idempotency key bound to tenant, operation and request hash; persist response atomically with side effect. Cursor pagination needs stable sort and tie-breaker. Version breaking changes, document deprecation and support migration.
## Security
Enforce authorization server-side per object and tenant; accept allowlisted fields; parameterize SQL; validate bytes and size limits; use TLS; avoid token logging; set CORS allowlist intentionally.
## Example flow
Client → gateway (rate limit) → API (auth + validation) → transaction → outbox → worker → external system. Use unique constraints on event IDs and acknowledge only after successful processing.
## Advanced
OpenAPI; REST vs RPC vs GraphQL; webhook signing, replay window and delivery; streaming/SSE; backpressure; contract testing; request correlation and trace propagation.
