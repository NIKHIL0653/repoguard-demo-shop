"""Unit tests for checkout flow."""

from __future__ import annotations

from orders.checkout import complete_checkout


def test_complete_checkout() -> None:
    result = complete_checkout("ord_123", 2500)
    assert result["order_id"] == "ord_123"
