"""Webhook handlers for demo shop."""

from __future__ import annotations


def handle_stripe_event(event_type: str, payload_id: str) -> str:
    """Handle incoming payment webhook event."""
    return f"ack:{event_type}:{payload_id}"

def format_audit_note(event_type: str) -> str:
    """Format safe audit string."""
    return f"audit:{event_type}"

