# PostgreSQL in depth

Read this when designing tables, writing RLS, building a queue on Postgres, or investigating slow queries. Checked December 2026. General database pitfalls are in `stacks.md` section 11.

## Tables and keys
- `bigint generated always as identity` for internal keys. When IDs are created in several places or shown publicly, use time-ordered UUIDv7: `uuidv7()` is built in since PostgreSQL 18, earlier versions need an extension or the application. Random UUIDv4 keys scatter inserts across large indexes. UUIDv7 reveals the creation time.
- `text` with a `check` instead of an arbitrary `varchar(255)`, `timestamptz` instead of `timestamp`, `numeric` or integer minor units for money.
- Index foreign key columns yourself. Without one, deleting a parent row scans the whole child table.

## Indexes
- Composite indexes: columns compared with `=` first, then the range or sort column.
- Partial index when queries always filter the same way: `create index on orders (created_at) where status = 'pending'`.
- GIN for `jsonb` containment and full-text search, BRIN for huge tables written in time order.
- Every index slows writes. Check `pg_stat_user_indexes` before adding another, and remember that replicas have their own counts.

## Reading a slow query
1. Find it in `pg_stat_statements`, ordered by total time, not only by the slowest single run.
2. Run `explain (analyze, buffers)` with realistic data. `analyze` really executes the statement; wrap writes in a transaction and roll back.
3. Look for: a sequential scan that discards most rows, estimates far from actual rows (run `analyze` on the table), nested loops with many iterations, sorts spilling to disk.

## Paging
`offset` reads and throws away every skipped row. Continue from the last row seen, with a unique column to break ties:

```sql
select id, created_at, total from orders
where user_id = $1 and (created_at, id) < ($2, $3)
order by created_at desc, id desc
limit 20;
-- index: (user_id, created_at desc, id desc)
```

## Row-Level Security

```sql
alter table orders enable row level security;
alter table orders force row level security;  -- also applies to the table owner

create policy orders_tenant on orders
  using (tenant_id = (select current_setting('app.tenant_id')::bigint))
  with check (tenant_id = (select current_setting('app.tenant_id')::bigint));
```

- Superusers and roles with `BYPASSRLS` ignore policies. Connect as an ordinary role, and run the RLS tests as that role.
- Set the tenant per transaction with `set_config('app.tenant_id', $1, true)`. A session-wide setting leaks to the next user of a pooled connection.
- Wrapping a stable function in `(select ...)` lets Postgres evaluate it once instead of per row. Do not wrap something that depends on the row.
- Index the columns used by policies.
- `security definer` functions run with their owner's rights: set `search_path = ''`, use full table names, check the caller inside, keep them out of the exposed schema, and revoke `execute` from roles that do not need it.
- Test as tenant A, as tenant B, and with no tenant set. Test writes as well as reads.

## Locks
- Lock several rows in one fixed order, for example `order by id for update`, before changing them. Opposite orders cause deadlocks.
- Retry on `40P01` (deadlock) and `40001` (serialization failure), repeating the **whole** transaction.
- Before DDL on a busy table: `set lock_timeout = '2s'`. A waiting `alter table` also blocks the queries queued behind it.
- Add constraints in two steps: `not valid`, then `validate constraint`.

## A queue in a table

```sql
update jobs set status = 'running', started_at = now(), attempts = attempts + 1
where id = (
  select id from jobs
  where status = 'pending' and run_at <= now()
  order by run_at, id
  limit 1
  for update skip locked
)
returning id, payload;
```

Workers skip each other's rows instead of waiting. Return jobs stuck in `running` after a time limit, cap attempts, and keep handlers idempotent because a job can run twice.

## Connections
- Use a pooler when many processes or serverless functions connect. Keep pools small; more connections than the server can work on makes everything slower.
- In transaction mode, session state such as `set`, advisory session locks, and `listen` does not survive between transactions. Check that the pooler version and driver support prepared statements.
- Set `statement_timeout` and `idle_in_transaction_session_timeout`.
