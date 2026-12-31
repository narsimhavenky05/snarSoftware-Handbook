# Cloud Engineer / Architect

Category: Infrastructure

## Responsibility
Design secure, dependable cloud infrastructure within cost and compliance constraints.

## Roadmap: foundation to advanced

- Foundation: Networking; IAM; VMs; object storage; databases; DNS.
- Intermediate: VPC/subnets; load balancing; managed services; backups; IaC; cost tagging.
- Advanced: Multi-account isolation; disaster recovery; multi-region trade-offs; cost optimization; governance.

## Tools and technologies
AWS/Azure/GCP, Terraform/OpenTofu, cloud CLIs. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Establish workload and constraints → design network/IAM → codify resources → validate security and cost → test failover → document ownership.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Deploy private app and database tiers, public load balancer, secret rotation and backup restore in a sandbox.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Discuss RTO/RPO, regional failure, shared responsibility and public/private endpoints.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
