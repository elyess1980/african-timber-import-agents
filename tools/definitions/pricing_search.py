"""Pricing search tool."""

from __future__ import annotations

from typing import Any


def pricing_search(query: str, user_id: str, top_k: int = 5) -> list[dict[str, Any]]:
    return [{"species": "Sapele", "grade": "A", "price_per_m3": 450.0, "currency": "EUR", "user_id": user_id}][:top_k]
