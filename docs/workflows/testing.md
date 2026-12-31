# Testing and quality engineering

## Layers
Unit tests isolate pure logic; integration tests exercise real boundaries (database/API); contract tests verify interface expectations; end-to-end tests exercise representative journeys. Balance confidence, speed and maintenance. Test failure conditions and authorization, not only happy path.
## Example
Input quantity must be positive integer within available stock. Test 0, -1, 1, stock, stock+1, fraction, null, invalid type; concurrent reservations should not exceed capacity. Unit validation alone cannot prove transaction safety.
## Practice
Use arrange/act/assert, deterministic fixtures, fixed clocks where appropriate, isolated databases, no production secrets. Test retries, cancellation, partial failure, duplicate events and migrations. Accessibility: keyboard, labels, visible focus, contrast, screen reader checks. Performance: representative load, latency percentiles, error rate, saturation.
## CI
Run format/lint, types, unit tests, integration against ephemeral DB, build, scan dependencies, publish reports. Use required checks and review. Investigate flaky tests rather than repeatedly rerunning them to hide failures.
