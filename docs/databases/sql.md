# SQL and relational databases

## Model
A row represents one entity/event at a stated grain. Primary key identifies it; foreign key enforces references; UNIQUE protects business constraints; CHECK guards row conditions. Normalize to avoid anomalies; denormalize intentionally with consistency plan.
```sql
CREATE TABLE purchase_order (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  supplier text NOT NULL,
  status text NOT NULL CHECK (status IN ('open','closed'))
);
CREATE TABLE receipt (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  po_id bigint NOT NULL REFERENCES purchase_order(id),
  qty integer NOT NULL CHECK (qty > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX receipt_po_time ON receipt(po_id, created_at);
SELECT p.id, COALESCE(SUM(r.qty),0) AS received
FROM purchase_order p LEFT JOIN receipt r ON r.po_id=p.id
GROUP BY p.id;
```
## Queries
WHERE filters rows; GROUP BY aggregates grain; HAVING filters groups; windows preserve rows; JOIN may multiply rows. NULL needs IS NULL, not = NULL. Parameterize all untrusted values. Use LIMIT with deterministic ORDER BY.
## Transactions
ACID: atomicity, consistency, isolation, durability. Isolation levels differ by DB; understand dirty/non-repeatable/phantom reads, write skew and lost update. Use conditional updates or locking for stock; retry serialization failures safely.
## Performance
EXPLAIN (ANALYZE, BUFFERS) on safe read-only staging query; measure rows estimated vs actual, scans, sorts, loops, index selectivity. Composite index order follows query patterns. Indexes add write/storage cost.
## Operations
Migrate expand → backfill → verify → contract; use backwards-compatible deploys. Back up, test restore, document RPO/RTO. Apply least privilege and monitor replication lag.
