"""LLM client factory (OpenAI-compatible providers)."""

from __future__ import annotations

import os

from openai import OpenAI


PROVIDER_BASE_URLS = {
    "openai": None,
    "groq": "https://api.groq.com/openai/v1",
}


def provider() -> str:
    return os.getenv("LLM_PROVIDER", "openai").lower()


def primary_model() -> str:
    return os.getenv("LLM_MODEL", "gpt-4o-mini")


def fallback_model() -> str:
    return os.getenv("LLM_FALLBACK_MODEL", "gpt-4o")


def api_key() -> str | None:
    if provider() == "groq":
        return os.getenv("GROQ_API_KEY")
    return os.getenv("OPENAI_API_KEY")


def make_client() -> OpenAI | None:
    key = api_key()
    if not key:
        return None
    base = PROVIDER_BASE_URLS.get(provider())
    if base:
        return OpenAI(api_key=key, base_url=base)
    return OpenAI(api_key=key)
