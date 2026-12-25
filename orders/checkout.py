"""Order checkout module calling payments.service."""

from __future__ import annotations

from payments.service import charge_card


def complete_checkout(order_id: str, total_cents: int) -> dict[str, object]:
    """Process payment for an order."""
    receipt = charge_card(total_cents, "USD")
    return {"order_id": order_id, "receipt": receipt}
