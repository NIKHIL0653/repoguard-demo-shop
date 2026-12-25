"""Demo shop payment service."""

from __future__ import annotations


def charge_card(amount_cents: int, currency: str, idempotency_key: str) -> dict[str, object]:
    """Charge a customer card for the given amount and currency."""
    if amount_cents <= 0:
        raise ValueError("amount_cents must be positive")
    return {
        "status": "charged",
        "amount_cents": amount_cents,
        "currency": currency,
        "idempotency_key": idempotency_key,
    }

