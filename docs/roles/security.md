# Application Security Engineer

Category: Security

## Responsibility
Identify and reduce software risks using authorized defensive work.

## Roadmap: foundation to advanced

- Foundation: Threat modeling; authentication; authorization; HTTP; secure coding.
- Intermediate: OWASP risks; dependency management; SAST/DAST; secrets; security testing.
- Advanced: Supply-chain integrity; security architecture; secure SDLC; incident coordination; abuse prevention.

## Tools and technologies
OWASP ASVS, dependency scanners, threat modeling tools, test proxies. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Model assets/trust boundaries → inspect design and code → test in authorized environment → prioritize findings → verify fix and regression.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Threat-model an API, correct insecure direct object references and SQL injection in a local intentionally vulnerable lab; add regression tests.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain authentication vs authorization, parameterization, least privilege and threat likelihood.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
