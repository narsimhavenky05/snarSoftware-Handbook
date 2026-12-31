# QA Engineer / SDET

Category: Quality

## Responsibility
Design risk-based test strategies and automate reproducible verification.

## Roadmap: foundation to advanced

- Foundation: Test design; equivalence classes; boundaries; HTTP; SQL; defect reports.
- Intermediate: Unit/integration/E2E; fixtures; mocks; API automation; CI reporting.
- Advanced: Contract tests; property-based testing; performance; trace analysis; flaky-test isolation; mutation testing.

## Tools and technologies
pytest, JUnit, Playwright, Postman, k6. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Analyze acceptance criteria → identify failure modes → build deterministic fixtures → run layered suites → reproduce defects → report evidence and release risks.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Automate a checkout suite with API contract, negative authorization and concurrent purchase tests.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain why a flaky E2E suite is unsafe, when to mock, and how to isolate regressions.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
