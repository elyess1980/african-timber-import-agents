"""Auth tests."""

import os

from api.middleware.auth import verify_api_key, get_user_keys


def test_verify_api_key():
    assert verify_api_key("abc", ["abc"]) is True
    assert verify_api_key("abc", ["xyz"]) is False
    assert verify_api_key(None, ["abc"]) is False


def test_get_user_keys_empty(monkeypatch):
    monkeypatch.delenv("API_KEYS", raising=False)
    assert get_user_keys() == []
