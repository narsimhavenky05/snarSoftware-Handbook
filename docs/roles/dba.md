# Database Administrator / Database Engineer

Category: Data & AI

## Responsibility
Maintain database correctness, recovery, security and performance.

## Roadmap: foundation to advanced

- Foundation: SQL; relational theory; transactions; indexes; roles; backup basics.
- Intermediate: EXPLAIN plans; locks; migrations; replication; monitoring; restore drills.
- Advanced: Failover; PITR; partitioning; vacuum/storage tuning; workload isolation; auditing.

## Tools and technologies
PostgreSQL, MySQL, SQL Server, psql, monitoring. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Baseline workload → inspect plans/locks → propose reversible change → test restore → apply and monitor → document capacity.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Build a PostgreSQL workload lab with indexes, replication concept demo, backups and measured restore objective.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Discuss MVCC, write amplification, replication lag, RPO/RTO and isolation.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
