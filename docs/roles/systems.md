# Systems / Kernel Engineer

Category: Systems

## Responsibility
Develop low-level runtime, kernel and hardware-facing components.

## Roadmap: foundation to advanced

- Foundation: C/Rust; assembly; memory layout; CPU privilege; compilation/linking.
- Intermediate: Interrupts; virtual memory; allocators; scheduling; synchronization; drivers.
- Advanced: SMP; cache coherency; user/kernel isolation; filesystems; ABI; fuzzing; performance.

## Tools and technologies
GCC/Clang, NASM, GDB, QEMU, perf. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Define invariants and hardware contract → inspect generated code → implement minimal subsystem → test emulated and real environments → debug faults → benchmark.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Extend a toy OS with a page allocator, protected user task and fault tests; document assumptions.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain page faults, interrupt vs exception, MMU, race conditions and ABI.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
