# Example: idempotent payment recording

Shows ports and adapters and idempotency using only Python 3.9+.

| File | Role |
|---|---|
| `domain.py` | Business rules |
| `service.py` | Use case and port |
| `sqlite_store.py` | Database adapter |
| `test_payments.py` | Tests, including retries and concurrent requests |

Run: `python -m unittest -v`

This only records a payment. It does not call a payment provider, authenticate users or expire keys. It has no inbound adapter; the tests call the use case directly.
