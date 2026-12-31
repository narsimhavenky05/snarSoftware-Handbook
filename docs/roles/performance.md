# Performance Engineer

Category: Quality

## Responsibility
Measure and improve latency, throughput and resource utilization without guessing.

## Roadmap: foundation to advanced

- Foundation: Big-O; profiling; OS/network basics; statistics.
- Intermediate: Load models; benchmarking; flame graphs; database query plans; memory profiling.
- Advanced: Tail latency; coordinated omission; queueing; capacity limits; regression budgets.

## Tools and technologies
k6, perf, browser devtools, OpenTelemetry. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Set workload and target → create repeatable baseline → profile bottleneck → change one variable → compare distributions → validate correctness.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Benchmark an API before/after index and cache changes; report p50/p95/p99 and resource cost.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain throughput vs latency, warm-up, percentiles and why averages hide problems.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
