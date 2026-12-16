import os
import json
import redis


def _client():
    return redis.Redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379/0"), decode_responses=True)


def get(key: str):
    try:
        v = _client().get(key)
        return json.loads(v) if v else None
    except Exception:
        return None


def set(key: str, value, ttl: int = 300) -> None:
    try:
        _client().setex(key, ttl, json.dumps(value))
    except Exception:
        pass
