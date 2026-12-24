"""Business rules. No database or web framework here."""


class InvalidPayment(Exception):
    pass


class KeyReused(Exception):
    """Same idempotency key sent with different data."""


def validate(amount_paise):
    # type() check: bool is a subclass of int and must be rejected.
    if type(amount_paise) is not int or amount_paise <= 0:
        raise InvalidPayment("amount must be a positive whole number of paise")
