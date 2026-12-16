"""Auth middleware (scaffold)."""

import hmac
import os
from typing import Optional


def verify_api_key(provided: Optional[str], allowed: list[str]) -> bool:
    if not provided or not allowed:
        return False
    return any(hmac.compare_digest(provided, k) for k in allowed)


def get_user_keys() -> list[str]:
    raw = os.getenv("API_KEYS", "")
    return [k for k in raw.split(",") if k.strip()]


def get_reviewer_keys() -> list[str]:
    raw = os.getenv("REVIEWER_API_KEYS", "")
    return [k for k in raw.split(",") if k.strip()]


def require_user_key(x_api_key: str | None = None) -> str:
    from fastapi import Header, HTTPException

    keys = get_user_keys()
    if not keys:
        raise HTTPException(status_code=503, detail="auth not configured")
    if not x_api_key or not verify_api_key(x_api_key, keys):
        raise HTTPException(status_code=401, detail="invalid api key")
    return x_api_key
