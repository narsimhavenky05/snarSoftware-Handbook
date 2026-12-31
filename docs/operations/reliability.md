# Production operations, incidents and performance

## Observability
Logs explain events, metrics summarize behavior, traces connect requests. Correlation IDs join evidence, but avoid sensitive data. Track latency percentiles, traffic, errors and saturation. Define user-facing SLIs and target SLO; alert on actionable error budget burn.
## Incident loop
Declare severity and roles → assess user impact → mitigate with reversible action → communicate status → validate recovery → record facts and timeline → blameless review → assign preventative actions. Avoid speculative root causes. Maintain runbooks and ownership.
## Performance
Measure realistic traffic and baseline p50/p95/p99. Inspect CPU, memory, I/O, locks, GC and queue age. Change one variable at a time. Test overload and graceful degradation; use timeouts, bounded pools, backpressure and load shedding.
## Recovery
RPO is acceptable data loss window; RTO acceptable recovery time. Backups without restore tests are unproven. Verify data integrity and application readiness, not merely backup file existence.
## Release safety
Canary or blue/green where feasible; use feature flags with lifecycle and metrics; schema compatibility; rollback artifacts; confirm system behavior after rollout.
