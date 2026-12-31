# System design interview and production method

## A repeatable framework
1. Clarify users, functional scope and explicit exclusions.
2. Specify latency, throughput, availability, durability, consistency, privacy and cost.
3. Estimate average/peak request rates, storage and bandwidth; state assumptions.
4. Define APIs, entity IDs, schema, indexes and ownership.
5. Draw components and request/data flows; start simple.
6. Find bottlenecks, failure modes and operational risks; compare alternatives.
7. Plan observability, security, migration, load tests, backup/restore and rollback.
## Sizing example
1 million actions/day ÷ 86,400 ≈ 11.6 actions/s average. With assumed 10× peak, design for about 116/s before load-testing. At 2 KB/action, roughly 2 GB/day raw decimal storage, excluding indexes, replication, metadata and retention. Numbers are illustrative, not measured.
## Distributed systems
Replication improves availability/read scale but may lag. Sharding distributes writes but complicates joins and hot keys. Under partition, systems trade availability against strong consistency (CAP applies under partition). Queues smooth bursts but require bounded backlog, consumer deduplication and visibility. Caches need TTL/invalidation and graceful fallback.
## Review
Do not invent throughput guarantees. State failure boundaries, source of truth, correctness invariants, data loss tolerance and why the simplest architecture meets goals.
