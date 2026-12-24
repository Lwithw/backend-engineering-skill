"""Outbound adapter: implements PaymentStore with SQLite."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY,
    user_id TEXT NOT NULL,
    idempotency_key TEXT NOT NULL,
    amount_paise INTEGER NOT NULL CHECK (amount_paise > 0),
    UNIQUE (user_id, idempotency_key)
)
"""


class SqliteStore:
    def __init__(self, path):
        self.path = path
        self._run(lambda db: db.execute(SCHEMA))

    def _run(self, work):
        db = sqlite3.connect(self.path, timeout=10)
        try:
            with db:  # one transaction: commit, or roll back on error
                return work(db)
        finally:
            db.close()

    def save_once(self, user_id, key, amount_paise):
        def work(db):
            db.execute(
                "INSERT INTO payments (user_id, idempotency_key, amount_paise) "
                "VALUES (?, ?, ?) ON CONFLICT (user_id, idempotency_key) DO NOTHING",
                (user_id, key, amount_paise),
            )
            return db.execute(
                "SELECT id, amount_paise FROM payments "
                "WHERE user_id = ? AND idempotency_key = ?",
                (user_id, key),
            ).fetchone()

        return self._run(work)

    def count(self):
        return self._run(lambda db: db.execute("SELECT COUNT(*) FROM payments").fetchone()[0])
