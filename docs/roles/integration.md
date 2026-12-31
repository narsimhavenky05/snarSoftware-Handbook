# Integration / ERP Engineer

Category: Application

## Responsibility
Connect enterprise workflows and systems using stable contracts and auditability.

## Roadmap: foundation to advanced

- Foundation: SQL; APIs; business processes; mapping; auth.
- Intermediate: ETL; webhooks; queues; ERP master data; reconciliation; schema mapping.
- Advanced: Idempotency; retries and dead-letter queues; versioned contracts; audit; segregation of duties.

## Tools and technologies
REST/SOAP, middleware, SAP concepts, message brokers. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Map source/target and ownership → define mapping and errors → build adapter → reconcile → test retries → monitor integration.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Integrate purchase orders with simulated ERP inventory, duplicate prevention and reconciliation reports.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain source of truth, duplicate events, reconciliation and compensating transactions.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
