"""Supervisor: routes only, no tools, no answers."""

from __future__ import annotations

from .router import route


def decide(user_input: str) -> str:
    r = route(user_input)
    return r.get("next_agent", "eudr_compliance")
