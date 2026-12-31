# Backend Engineer

Category: Application

## Responsibility
Design and operate reliable APIs, persistence and business logic.

## Roadmap: foundation to advanced

- Foundation: HTTP; REST; SQL; one language (Python/TS/Java/Go); validation; authentication.
- Intermediate: Framework routing; service/repository boundaries; migrations; transactions; queues; integration testing.
- Advanced: Idempotency; isolation anomalies; caching; async processing; distributed consistency; observability; multi-tenancy.

## Tools and technologies
FastAPI/NestJS/Spring, PostgreSQL, Redis, OpenAPI. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Clarify invariants → specify API and errors → model data → implement transaction boundaries → test conflicts and authorization → ship migration and canary → monitor latency/errors.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Implement a purchase-order API with line items, RBAC, idempotency key, stock reservation, audit log, worker and integration tests.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Describe deadlock retries, N+1 queries, optimistic concurrency, rate limits and a safe migration.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
