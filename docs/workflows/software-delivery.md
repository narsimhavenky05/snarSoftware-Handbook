# End-to-end software delivery workflow

## From idea to production
1. Discovery: describe user problem, stakeholders, constraints and measurable outcome.
2. Requirements: PRD, user stories, functional and nonfunctional needs, acceptance criteria, out-of-scope.
3. Design: data model, API contract, sequence diagram, threat model, failure cases, estimates and ADR.
4. Implementation: branch from current main, code small slices, use fixtures and migrations; never commit credentials.
5. Verification: lint, typecheck, unit/integration/contract/E2E/security checks; test authorization and accessibility as relevant.
6. Review: concise PR, repro steps, test evidence, compatibility, migration/rollback strategy. Resolve feedback; do not merge failing required checks.
7. Release: immutable artifact, staging, configuration validation, controlled rollout and monitoring.
8. Operate: SLO, logs/metrics/traces, incident triage, backups/restores, postmortems and debt backlog.
## Example ticket
As a warehouse operator, record receiving against a PO. Given remaining quantity 15, receiving 10 succeeds and persists audit event; receiving 20 rejects without partial update. Duplicate idempotency key with same payload repeats prior outcome; mismatched payload is rejected. Authorize warehouse roles only. Include test evidence and transaction behavior.
## Definition of done
Acceptance met; documented decisions; tests deterministic; no secrets; observability and rollback; approved PR; deploy verified. Handle exceptions explicitly rather than silently removing gates.
