# Desktop Application Engineer

Category: Application

## Responsibility
Build installed desktop software with OS integration and safe update mechanisms.

## Roadmap: foundation to advanced

- Foundation: GUI events; files; processes; threading; IPC; packaging.
- Intermediate: Window/state management; native integrations; accessibility; installers; sandboxing.
- Advanced: Memory profiling; background services; signed updates; backwards-compatible file formats; crash reporting.

## Tools and technologies
Qt, .NET, Tauri, Electron, native SDKs. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Define platform support → design UI and worker boundary → implement file and IPC access → test upgrades → package/sign → stage updates.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Create a local document indexer with cancellation, progress, search and safe settings migration.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain UI-thread blocking, IPC trust, update rollback and filesystem race conditions.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
