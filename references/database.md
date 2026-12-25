# Database, transactions, idempotency and migrations

## Schema

- Decide what each table owns, what is unique and what may be empty.
- Use foreign keys, `UNIQUE`, `NOT NULL` and `CHECK` constraints.
- Money: integer minor units (paise, cents) or exact decimal, with the currency. Define rounding.
- Time: store moments (created, paid) as UTC instants. Store calendar dates (birthday, expiry date) as dates, without time-zone conversion. For future local schedules (opening hours, repeating appointments), keep the local time and IANA time zone, e.g. `Asia/Kolkata`.
- Add indexes for real queries (see Indexing below).
- Plan how long data is kept and how it is deleted.

## Data modelling

- **Normalise first:** store each fact once. Duplicate only for a measured need or to keep history, such as the price at the time of an order.
- **Deleting:** a hard delete removes the row. A soft delete marks it, keeps history, and must be filtered in every query. Personal data may still need real deletion.
- **History:** for money and important actions, record who changed what and when.
- **States:** list the allowed changes, e.g. `placed -> paid -> delivered`, and reject all others.

## Indexing

An index helps the database find rows without reading the whole table.

- Index columns often used to filter, join or sort.
- In a combined index, column order matters.
- Unique constraints usually create an index already.
- Every index takes space and slows writes, so do not index everything.
- Check the query plan (often `EXPLAIN`) before and after.

## Transactions

A transaction makes several writes succeed or fail together.

Transferring money is two writes. If the second fails, the first must be undone.

- Keep transactions short.
- Do not call external services while a transaction is open.
- Know your isolation level (below) and how your database locks.
- Retry only temporary errors such as deadlocks and serialisation failures. Retry the **whole** transaction, a limited number of times, with increasing random delays, within the request's deadline. Make sure a retry cannot repeat outside actions such as charges or emails.
- A transaction alone does not stop all races. For limited stock, update atomically:

```sql
UPDATE items SET stock = stock - 1 WHERE id = ? AND stock > 0;
-- zero rows changed means sold out
```

## Isolation levels

How much concurrent transactions can see of each other.

| Level | What can still go wrong (SQL standard) |
|---|---|
| Read committed | Reading a row twice can give different values |
| Repeatable read | New matching rows may appear |
| Serializable | Behaves as if one at a time; be ready to retry failures |

Defaults and behaviour differ between databases, so check yours. Use constraints, atomic updates or locks for critical rules, and serializable when a rule spans several rows that these cannot protect.

## Two people editing the same record

| Locking | How | Use when |
|---|---|---|
| Optimistic | Keep a `version` column; update only if it is unchanged, else report a conflict | Clashes are rare |
| Pessimistic | Lock the row (`SELECT ... FOR UPDATE`) inside a short transaction | Clashes are likely |

```sql
UPDATE orders SET status = ?, version = version + 1 WHERE id = ? AND version = ?;
-- zero rows changed: someone else updated it first
```

## Idempotency

An operation is **idempotent** if repeating it has the same effect as doing it once. It matters because users double-click and clients retry after timeouts.

1. The client sends a unique `Idempotency-Key` and reuses it on retry.
2. The server stores the key, scoped to the user, with a `UNIQUE` constraint.
3. The key and the business write are saved in the **same transaction**.
4. A repeat returns the stored result.
5. The same key with different data is rejected as a conflict.
6. Define how long keys are kept.

Checking "does this key exist?" and then inserting is not enough: two requests can both pass the check. The constraint is what protects you.

For external side effects, pass an idempotency key to the provider if it supports one, and reconcile uncertain results. To publish an event reliably after a write, use an **outbox**: save the event in the same transaction and let a worker send it.

## Queries

- Use parameterised queries. Never build SQL by joining user input.
- Avoid N+1 queries (one query per item in a list) and unbounded scans.
- Set connection pool limits and timeouts.
- Watch slow queries, lock waits and pool exhaustion.

## Migrations

A migration is a versioned schema change. Treat it as production code.

- Use the project's migration tool. No manual changes, and no ORM auto-migrate in production.
- Never edit a migration already applied to a shared database; add a new one.
- Test on an empty database and on a copy of the previous schema with synthetic data.
- Check how long it locks tables.
- Plan recovery. A "down" script does not bring back deleted data.
- Do not run production migrations without approval.

To change something without downtime, use **expand and contract**: add the new form, deploy code that handles both, backfill in restartable batches, verify, switch over, then remove the old form.
