# Platform Engineer

Category: Infrastructure

## Responsibility
Provide self-service paved roads for development teams.

## Roadmap: foundation to advanced

- Foundation: Linux; APIs; containers; CI/CD; infrastructure fundamentals.
- Intermediate: Service templates; internal developer portal; identity; provisioning; policy as code.
- Advanced: Multi-tenancy; golden paths; developer experience; platform SLOs; cost allocation.

## Tools and technologies
Backstage, Kubernetes, Terraform/OpenTofu, GitOps. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Interview developer teams → define contract/template → automate resources and credentials → add guardrails → measure adoption and lead time.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Build a self-service service catalog that provisions a sample API with CI, telemetry and environment defaults.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
How do you prevent platform lock-in, manage template versions and measure platform value?

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
