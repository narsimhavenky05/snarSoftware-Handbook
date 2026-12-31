# Data Engineer

Category: Data & AI

## Responsibility
Deliver trustworthy datasets and dependable batch/stream pipelines.

## Roadmap: foundation to advanced

- Foundation: Python; SQL; relational models; files; ETL/ELT.
- Intermediate: Orchestration; incremental loads; schema evolution; partitioning; data quality.
- Advanced: CDC; stream time and watermarks; lineage; backfill; data contracts; lakehouse formats.

## Tools and technologies
Airflow/Dagster, dbt, Spark, Kafka, DuckDB. Choose one primary stack first; tool choices vary by employer.

## Professional workflow
Define source and freshness → model target → ingest with checkpoint → validate and transform → schedule → monitor and backfill.

## Daily working checklist
- Read the ticket and acceptance criteria. Identify unclear requirements, dependencies and risks.
- Establish a reproducible local environment and baseline before changing behavior.
- Make small reviewable changes; record the assumptions, tests and trade-offs.
- Validate the outcome against the acceptance criteria and relevant failure cases.
- Communicate blockers early; attach evidence to the review; verify after release.

## Portfolio capstone
Build an incremental sales warehouse with deduplication, quality checks and reproducible backfill.

**Evidence to include:** repository with setup instructions, architecture or workflow diagram, representative inputs, test results, explicit known limitations, and a short demonstration. Use synthetic or authorized data only.

## Interview and practical assessment
Explain at-least-once delivery, late events, partition pruning and slowly changing dimensions.

## Progress checkpoints
- [ ] Explain fundamental concepts and solve a small task without copying a solution.
- [ ] Complete an independent working project with tests.
- [ ] Diagnose an intentionally introduced failure with evidence.
- [ ] Explain design decisions and their alternatives.
- [ ] Review a peer change and operate a deployed or simulated system.

See [common engineering workflow](../workflows/software-delivery.md) and [project playbook](../projects/portfolio.md).
