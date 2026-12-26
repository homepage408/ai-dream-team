# Backend architecture patterns

## Concurrency and money
- **Stock or balances**: one atomic statement, `UPDATE products SET stock = stock - $n WHERE id = $id AND stock >= $n`, then check the row count. Reading first and writing later loses to two concurrent requests.
- **More complex flows**: `SELECT ... FOR UPDATE` with a consistent lock order, or a version column (optimistic lock). Keep transactions short; do not make HTTP calls inside them.
- **Schedule conflicts**: an exclusion constraint in PostgreSQL, not a check in the application.
- **Idempotency key** for creating orders, paying, and sending: store the key with a unique constraint per user, a hash of the request body, and the result. The same key with a different body is rejected.
- **Ledger**: record immutable entries; the balance is their sum. Correct with a reversing entry.

## States and flows
Model orders, payments, and shipments as state machines with a list of valid transitions. Keep payment status separate from order status. Update conditionally on the old status: `UPDATE ... WHERE id = $1 AND status = 'pending'`.

## Payments
- Paid status comes from a verified webhook or a check against the gateway, not from the redirect page.
- Match the amount, currency, and order number.
- Webhooks can arrive duplicated, late, or out of order. Accept quickly, process in a queue, and run periodic reconciliation.
- Do not store card data; use the gateway's tokenization.

## Queues and events
- Assume every message can arrive more than once; consumers must be idempotent.
- **Transactional outbox** when a data change and a message must go together: write the message to a table in the same transaction and let a worker send it.
- Retry with backoff, a maximum number of attempts, a dead-letter queue, and an alert when it is not empty.

## APIs
- Be consistent in naming, error format (for example RFC 9457), and pagination. Use cursors for large or frequently changing data.
- Breaking changes need a new version. Old mobile apps keep calling the old API.
- Document with OpenAPI that is generated from, or tested against, the code.

## Database and performance
- Measure first: `EXPLAIN ANALYZE`, slow query log, traces. Do not guess.
- Order of investigation: N+1, missing indexes or wrong column order, fetching too much data, and only then caching.
- Cache: define the key (include tenant and user), lifetime, and invalidation. Prevent stampedes when entries expire together.
- Size the connection pool against the database limit, especially on serverless.
- Migrations on large tables: build indexes concurrently, backfill in batches, set a lock timeout.

## Multi-tenancy
Default: shared tables with `tenant_id` and RLS. Separate schemas or databases when isolation is mandated or a customer is very large. Include the tenant in unique constraints, cache keys, file paths, and queue messages.

## Observability
Structured logs, metrics (rate, errors, duration), and traces with OpenTelemetry. The correlation ID follows the request into workers. Alert on symptoms users feel. Keep liveness separate from readiness.

## Reliability
- A timeout on every call, circuit breakers for fragile third parties, and clear fallback behavior.
- Automatic backups with scheduled restore tests. Decide how much data may be lost and how long downtime may last.
- Graceful shutdown: stop accepting, finish what is running.
