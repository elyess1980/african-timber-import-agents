"""Webhook route."""

import hmac
import hashlib
import os

from fastapi import APIRouter, HTTPException, Request, Header

from tools.definitions.idempotency_tool import is_duplicate

router = APIRouter()


def verify_body(secret: str, body: bytes, signature: str) -> bool:
    expected = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)


@router.post("/webhook")
async def webhook(request: Request, idempotency_key: str | None = Header(default=None, alias="Idempotency-Key")) -> dict:
    secret = os.getenv("WEBHOOK_SECRET", "")
    if not secret:
        raise HTTPException(status_code=503, detail="webhook not configured")
    body = await request.body()
    signature = request.headers.get("X-Signature", "")
    if not verify_body(secret, body, signature):
        raise HTTPException(status_code=401, detail="invalid signature")
    if idempotency_key and is_duplicate(idempotency_key):
        return {"status": "duplicate", "replayed": True}
    return {"status": "ok"}
