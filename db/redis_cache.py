"""Redis cache helpers."""

from __future__ import annotations

import os

import redis


def redis_url() -> str:
    return os.getenv("REDIS_URL", "redis://localhost:6379/0")


def get_client():
    return redis.from_url(redis_url(), decode_responses=True)


def cache_get(key: str):
    try:
        return get_client().get(key)
    except Exception:  # noqa: BLE001
        return None


def cache_set(key: str, value: str, ttl: int = 300) -> None:
    try:
        get_client().setex(key, ttl, value)
    except Exception:  # noqa: BLE001
        pass
