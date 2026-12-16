"""Webhook tests."""

from api.routes.webhooks import verify_body


def test_verify_body():
    secret = "s"
    body = b"hello"
    import hmac, hashlib

    sig = hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
    assert verify_body(secret, body, sig) is True
    assert verify_body(secret, body, "bad") is False
