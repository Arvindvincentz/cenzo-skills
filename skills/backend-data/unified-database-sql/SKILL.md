---
name: unified-database-sql
description: Unified database design, PostgreSQL query/schema/RLS optimization, and zero-downtime migration workflows across PostgreSQL, Prisma, Drizzle, Kysely, Django, and golang-migrate.
sources:
  - ECC-main/ECC-main/skills/database-migrations/SKILL.md
  - ECC-main/ECC-main/skills/postgres-patterns/SKILL.md
  - C:/Users/mrleo/.agents/skills/database-design/SKILL.md
  - C:/Users/mrleo/.agents/skills/supabase-postgres-best-practices/SKILL.md
---

# Unified Database & SQL

Context-driven database/ORM selection, PostgreSQL performance and Row Level Security (RLS) patterns, and safe forward-only production migrations.

## When to Use

- Choosing a database engine (PostgreSQL, Neon, Turso, SQLite) or ORM/query builder (Drizzle, Prisma, Kysely) for a project's runtime context.
- Designing tables, column types, relationships, indexes, or PostgreSQL RLS policies.
- Writing schema or data migrations (adding columns/indexes on large tables, zero-downtime column renames, batched backfills).
- Troubleshooting slow queries, N+1 access patterns, locking, connection exhaustion, table bloat, or tenant isolation issues.

## Core Workflow

1. **Select Engine, ORM & Schema Types**
   - Choose the database and ORM for the deployment context rather than defaulting blindly (e.g., SQLite may fit simple apps better than PostgreSQL).
   - Normalize structured relational data instead of storing unstructured JSON; define primary keys and foreign-key relationships up front.
   - **PostgreSQL column types:** Prefer `bigint` for IDs (avoid `int`, random UUID), `text` (avoid `varchar(255)`), `timestamptz` (avoid `timestamp`), `numeric(10,2)` for money (avoid `float`), and `boolean` for flags (avoid `varchar`/`int`).

2. **Optimize Queries, Indexes & Security (Priority Order)**
   - Apply Postgres rules in impact order: **1. Query Performance (`query-`)** -> **2. Connection Management (`conn-`)** -> **3. Security & RLS (`security-`)** -> **4. Schema Design (`schema-`)** -> **5. Concurrency & Locking (`lock-`)** -> **6. Data Access Patterns (`data-`)** -> **7. Monitoring & Diagnostics (`monitor-`)** -> **8. Advanced Features (`advanced-`)**.
   - **Index selection:** B-tree for `=`/`>`; composite `(equality_col, range_col)` (equality first, range second); covering `INCLUDE (...)` to avoid heap lookups; partial `WHERE deleted_at IS NULL` for active subsets; GIN for `jsonb @>` and `tsvector @@`; BRIN for time-series ranges. Always index foreign keys.
   - **Access & concurrency patterns:** Use cursor pagination (`WHERE id > $last_id ORDER BY id LIMIT 20`) instead of `OFFSET`, `INSERT ... ON CONFLICT DO UPDATE` for upserts, and `SELECT ... FOR UPDATE SKIP LOCKED` for worker queues.
   - **Security & RLS:** Wrap auth functions in a `SELECT` inside RLS policies (`USING ((SELECT auth.uid()) = user_id)`); lock down default privileges (`REVOKE ALL ON SCHEMA public FROM public`).

3. **Author Safe, Forward-Only Migrations**
   - Every change goes through a migration file; migrations are immutable once deployed in production (roll back with new forward migrations) and separate DDL (schema) from DML (data backfills).
   - **Adding columns:** Nullable columns or PostgreSQL 11+ non-volatile defaults skip table rewrites, but still acquire `ACCESS EXCLUSIVE` lock — keep transactions short and set `lock_timeout`. Volatile defaults (e.g., `clock_timestamp()`) force a table rewrite.
   - **Adding indexes:** Always run `CREATE INDEX CONCURRENTLY` on existing/large tables outside a transaction block (in Prisma, generate with `npx prisma migrate dev --create-only` and write the SQL manually).
   - **Zero-downtime rename (Expand-Contract):**
     1. *Expand:* Add new column; deploy app reading OLD and writing BOTH atomically; drain old-only writers; backfill in bounded PK batches (`READ COMMITTED`, `SET LOCAL lock_timeout = '2s'`, `WHERE new IS DISTINCT FROM old`); validate zero mismatches.
     2. *Migrate:* Deploy app reading NEW while keeping dual writes throughout the rollback window.
     3. *Contract:* Stop backfill, transfer constraints/indexes, drain non-app old-column readers, deploy app using only NEW, then drop old column in a separate migration.
   - **Tool commands:** Prisma (`migrate dev` / `migrate deploy` / `generate`), Drizzle (`drizzle-kit generate` / `migrate`), Kysely (`kysely migrate make/latest/down` typing `db: Kysely<any>`), Django (`makemigrations` / `migrate`, `SeparateDatabaseAndState` before dropping columns), `golang-migrate` (`migrate create` / `up` / `down` / `force`).

4. **Verify & Monitor**
   - Test migrations against production-sized data copies before release and review lock modes/hold times.
   - Enable `pg_stat_statements`; audit unindexed FKs (`pg_constraint` vs `pg_index`), slow queries (`mean_exec_time > 100`), dead tuples (`pg_stat_user_tables`), and configure `max_connections`, `work_mem`, `idle_in_transaction_session_timeout`, and `statement_timeout`.

## Rules & Checklists

- [ ] Database and ORM match deployment context; relationships and indexing strategy planned before implementation.
- [ ] Every schema/data change is a separate, immutable migration with UP and DOWN (or explicit irreversible note) and documented rollback plan.
- [ ] New columns on populated tables are nullable or use PG 11+ non-volatile defaults; `lock_timeout` is bounded.
- [ ] Indexes on existing tables are created `CONCURRENTLY` outside transaction blocks; foreign keys are indexed.
- [ ] Large backfills commit in bounded batches (`FOR UPDATE SKIP LOCKED` or PK ranges) with `IS DISTINCT FROM` idempotency.
- [ ] RLS policies wrap `auth.uid()` in `(SELECT ...)`; column drops wait until after code references are deployed out.

## Anti-Patterns

- Altering production databases manually or editing migrations that have already run in production.
- Adding a `NOT NULL` column without a default to a populated table (fails with `SQLSTATE 23502`), or creating inline/non-concurrent indexes on large tables (blocks writes).
- Mixing schema DDL and large DML backfills in one migration, or updating an entire table in a single transaction.
- Fetching old column values into application memory and writing stale snapshots back during an expand-contract backfill.
- Dropping a column before deploying code that removes all references, using `SELECT *` in production, skipping indexes, ignoring N+1 queries, or storing relational data in JSON.
