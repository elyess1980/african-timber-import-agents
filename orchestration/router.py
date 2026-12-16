"""Supervisor routing (structured output)."""

from __future__ import annotations

import json
import os
import random
import time
from pathlib import Path

from orchestration.llm import make_client, primary_model, fallback_model

ROUTE_SCHEMA = {
    "type": "object",
    "properties": {
        "intent": {"type": "string"},
        "next_agent": {"type": "string"},
        "reason": {"type": "string"},
    },
    "required": ["intent", "next_agent", "reason"],
    "additionalProperties": False,
}

STRUCTURED_OUTPUT_MODE = "json_schema"

PROMPT_PATH = Path("prompts/library/supervisor.txt")


def _load_prompt() -> str:
    try:
        return PROMPT_PATH.read_text(encoding="utf-8")
    except OSError:
        return ""


def route(user_input: str) -> dict:
    """Route user input to a specialist. Falls back to eudr_compliance if no key."""
    client = make_client()
    if client is None:
        return {"intent": "general", "next_agent": "eudr_compliance", "reason": "no api key"}

    prompt = _load_prompt()
    models = [primary_model(), fallback_model()]
    last_exc: Exception | None = None

    for model in models:
        for attempt in range(3):
            try:
                resp = client.chat.completions.create(
                    model=model,
                    messages=[
                        {"role": "system", "content": prompt},
                        {"role": "user", "content": user_input},
                    ],
                    response_format={
                        "type": "json_schema",
                        "json_schema": {
                            "name": "route",
                            "schema": ROUTE_SCHEMA,
                            "strict": True,
                        },
                    },
                )
                return json.loads(resp.choices[0].message.content)
            except Exception as exc:  # noqa: BLE001
                last_exc = exc
                msg = str(exc).lower()
                if "per day" in msg or "tpd" in msg or "daily" in msg:
                    return {
                        "intent": "general",
                        "next_agent": "eudr_compliance",
                        "reason": "daily quota exhausted",
                    }
                if "429" in msg or "rate" in msg:
                    time.sleep(min(2 ** attempt, 8) + random.random())
                    continue
                break  # non-rate-limit error: try next model
        # end attempts
    return {
        "intent": "general",
        "next_agent": "eudr_compliance",
        "reason": f"router error: {last_exc}",
    }