# Developer Tools / Build Engineer

Category: Systems

## Responsibility
Improve build, testing and development feedback with reproducible tooling.

## Roadmap: foundation to advanced

- Foundation: Git; shell; language toolchains; build systems; dependency management.
- Intermediate: CLI design; package management; AST basics; build cache; CI tooling.
- Advanced: Hermetic builds; reproducibility; incremental builds; artifact provenance; compiler tooling.

## Tools and technologies
Make/CMake, Bazel concepts, npm/pip, GitHub Actions. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Measure developer bottleneck → define CLI contract → implement deterministic tooling → test environments → version and distribute.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Build a cross-platform environment doctor with structured diagnostics and reproducible fixtures.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain cache keys, dependency lockfiles, reproducible builds and exit codes.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
