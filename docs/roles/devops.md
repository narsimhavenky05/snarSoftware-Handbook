# DevOps Engineer

Category: Infrastructure

## Responsibility
Automate safe software delivery and infrastructure operations.

## Roadmap: foundation to advanced

- Foundation: Linux; shell; Git; networking; YAML; containers.
- Intermediate: CI pipelines; artifacts; infrastructure as code; secrets; deployment patterns.
- Advanced: Supply-chain security; progressive delivery; ephemeral environments; drift detection; recovery drills.

## Tools and technologies
GitHub Actions, Docker, Terraform/OpenTofu, Kubernetes. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Build reproducible artifact → run tests/scans → publish immutable artifact → provision environment → deploy with health gates → roll back if necessary.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Create a pipeline for a typed API with lint/test/build, image scanning, staging and rollback runbook.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain build vs release, secrets scoping, immutable artifacts and blue/green vs canary.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
