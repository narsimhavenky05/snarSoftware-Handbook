# Site Reliability Engineer

Category: Infrastructure

## Responsibility
Maintain service reliability through objectives, automation and incident response.

## Roadmap: foundation to advanced

- Foundation: Linux; networking; monitoring; logs; scripting; service architecture.
- Intermediate: SLIs/SLOs; alerting; on-call; runbooks; capacity planning; incident reviews.
- Advanced: Error budgets; burn rates; chaos experiments; load shedding; distributed tracing; toil reduction.

## Tools and technologies
Prometheus, Grafana, OpenTelemetry, Kubernetes. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Define customer-facing SLI → set SLO → instrument → alert on actionable symptoms → mitigate incident → review causes and automate.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Instrument a demo API, induce latency and failure, alert on error-budget burn, write blameless postmortem.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Compare availability vs durability, SLI vs SLA, saturation and alert fatigue.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
