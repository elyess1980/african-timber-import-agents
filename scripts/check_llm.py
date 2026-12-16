"""Verify LLM provider connectivity.

Run: uv run python scripts/check_llm.py
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

try:
    from dotenv import load_dotenv

    load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=False)
except Exception:  # noqa: BLE001
    pass

from openai import AsyncOpenAI

from orchestration.aio import run_async
from orchestration.llm import api_key, primary_model, provider, PROVIDER_BASE_URLS


async def main() -> int:
    key = api_key()
    if not key:
        print(f"FAIL: API key not set for provider {provider()}")
        return 1
    model = primary_model()
    base = PROVIDER_BASE_URLS.get(provider())
    kwargs = {"api_key": key}
    if base:
        kwargs["base_url"] = base
    client = AsyncOpenAI(**kwargs)
    try:
        resp = await client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Reply with the single word: OK"}],
            max_tokens=5,
            temperature=0,
        )
        text = (resp.choices[0].message.content or "").strip()
        print(f"Provider: {provider()}")
        print(f"Model: {model}")
        print(f"Response: {text}")
        print("OK: LLM check passed")
        return 0
    except Exception as exc:  # noqa: BLE001
        print(f"FAIL: {type(exc).__name__}: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(run_async(main()))
