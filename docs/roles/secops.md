# Security Operations / Cloud Security Engineer

Category: Security

## Responsibility
Detect and respond to authorized security events and harden environments.

## Roadmap: foundation to advanced

- Foundation: Linux; networks; IAM; log analysis; security fundamentals.
- Intermediate: Detection rules; incident triage; asset inventory; vulnerability management; containment playbooks.
- Advanced: Cloud posture; identity attack detection; forensic preservation; detection engineering; tabletop exercises.

## Tools and technologies
SIEM, EDR, cloud audit logs, MITRE ATT&CK. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Establish baseline → triage alerts → preserve evidence → scope impact → contain with approval → recover and tune detections.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Generate benign simulated audit events in a sandbox; write detection rules, escalation guide and incident timeline.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Discuss false positives, evidence preservation, key rotation and severity classification.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
