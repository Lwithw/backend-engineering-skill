"""Use case and the port (interface) it needs."""
from typing import Protocol

from domain import KeyReused, validate


class PaymentStore(Protocol):
    def save_once(self, user_id: str, key: str, amount_paise: int) -> tuple[int, int]:
        """Atomically save, or return the existing (payment_id, amount_paise)."""
        ...


def record_payment(store: PaymentStore, user_id: str, key: str, amount_paise: int) -> int:
    validate(amount_paise)
    payment_id, stored_amount = store.save_once(user_id, key, amount_paise)
    if stored_amount != amount_paise:
        raise KeyReused("idempotency key already used for another amount")
    return payment_id
