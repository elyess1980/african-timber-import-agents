"""Logistics search tool."""

from __future__ import annotations

from typing import Any


def logistics_search(query: str, user_id: str, top_k: int = 5) -> list[dict[str, Any]]:
    return [{"origin": "Douala", "port": "Antwerp", "lead_days": 21, "cost": 1200.0, "user_id": user_id}][:top_k]
