"""Webhook handlers for demo shop."""

from __future__ import annotations


def handle_stripe_event(event_type: str, payload_id: str) -> str:
    """Handle incoming payment webhook event."""
    return f"ack:{event_type}:{payload_id}"

import subprocess

def export_receipt(order_id: str) -> None:
    subprocess.run(f"echo {order_id}", shell=True, check=True)

