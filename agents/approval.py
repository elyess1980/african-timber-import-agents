"""Approval gate: write actions require human approval, re-verified in code."""

from __future__ import annotations

WRITE_ACTIONS = {"send_email", "place_order", "file_declaration"}


def requires_approval(action: str) -> bool:
    """Whether an action requires human approval."""
    return action in WRITE_ACTIONS


def reverify_approved(action: str, approved: bool) -> bool:
    """Re-verify approval at execution time. Read-only actions pass."""
    if not requires_approval(action):
        return True
    return bool(approved)