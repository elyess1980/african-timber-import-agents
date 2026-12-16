"""Conversation memory (scaffold)."""

from __future__ import annotations

_STORE: dict[str, list[dict]] = {}


def get_history(session_id: str) -> list[dict]:
    return list(_STORE.get(session_id, []))


def append(session_id: str, message: dict) -> None:
    _STORE.setdefault(session_id, []).append(message)


def clear(session_id: str) -> None:
    _STORE.pop(session_id, None)
