# NoSQL, caching, analytics and database selection

## Choose by access pattern
Relational DB for integrity/joins/transactions. Document DB for aggregates with evolving schema; validate and plan index/duplication. Key-value store for fast lookup, TTL and ephemeral state. Wide-column store for partition-key driven scale. Graph DB for traversal of relationships. Search engine for text relevance and faceting; warehouse for analytical scans.
## Cache patterns
Cache-aside: read cache, on miss load DB, populate with TTL. On write invalidate or update carefully; races and stale reads remain. Use versioned keys, bounded TTL, stampede protection and graceful fallback. Never make an evictable cache the only durable source.
## Data pipelines
Transactional OLTP optimizes point accesses; OLAP groups/scans columnar data. Fact table has declared grain; dimensions describe context. CDC captures changes; deduplicate by event ID and handle schema evolution/checkpointing.
## Review matrix
Ask: access pattern, transaction need, cardinality, consistency, latency, durability, restore, cost, operational skill and portability. Start PostgreSQL unless evidence justifies a specialized store; benchmark real workloads.
