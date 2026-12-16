"""Webhook HMAC verification helper."""

from __future__ import annotations

import hashlib
import hmac


def verify_signature(secret: str, body: bytes, signature: str) -> bool:
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)
