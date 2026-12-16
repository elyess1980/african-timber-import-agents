"""Idempotency helper (Redis-backed, with in-memory fallback)."""

from __future__ import annotations

from db.redis_cache import get_client

_seen: set[str] = set()
DEFAULT_TTL = 86400  # 24 hours


def _redis():
    try:
        return get_client()
    except Exception:  # noqa: BLE001
        return None


def is_duplicate(key: str, ttl: int = DEFAULT_TTL) -> bool:
    """Return True if *key* was already seen. The first call records it.

    Uses Redis ``SET NX EX`` when Redis is reachable so the key survives a
    restart. Falls back to an in-memory set when Redis is unavailable.
    """
    client = _redis()
    if client is not None:
        try:
            first = client.set(f"idempotency:{key}", "1", nx=True, ex=ttl)
            return not bool(first)
        except Exception:  # noqa: BLE001
            pass
    if key in _seen:
        return True
    _seen.add(key)
    return False
