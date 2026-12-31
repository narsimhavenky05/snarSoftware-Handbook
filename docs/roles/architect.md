# Software / Solutions Architect

Category: Leadership

## Responsibility
Lead system-level trade-offs, interfaces and technical direction.

## Roadmap: foundation to advanced

- Foundation: Requirements; programming; networking; database; design patterns.
- Intermediate: C4 diagrams; architecture decisions; quality attributes; integration patterns; estimates.
- Advanced: Distributed systems; evolutionary architecture; domain boundaries; security/cost trade-offs; governance.

## Tools and technologies
C4, ADRs, Mermaid, load-test tools. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Elicit functional/nonfunctional goals → model boundaries → evaluate options → validate with spike → record ADR → review production evidence.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Design a multi-tenant procurement platform with ADRs, sizing estimates, threat model and recovery plan.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain why modular monolith vs microservices, consistency trade-offs, and decision reversibility.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
