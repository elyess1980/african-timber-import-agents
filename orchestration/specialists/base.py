"""Base specialist helper."""

from __future__ import annotations

import os
from pathlib import Path

from orchestration.llm import make_client, primary_model
from governance.guardrails.safety import tidy_answer


def load_prompt(name: str) -> str:
    p = Path("prompts/library") / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def run_specialist(prompt_file: str, tools: dict, user_input: str, user_id: str) -> str:
    client = make_client()
    if client is None:
        return tidy_answer(f"[{prompt_file}] no api key; tools available: {list(tools)}")
    try:
        resp = client.chat.completions.create(
            model=primary_model(),
            tool_choice="none",
            messages=[
                {"role": "system", "content": load_prompt(prompt_file)},
                {"role": "user", "content": user_input},
            ],
        )
        return tidy_answer(resp.choices[0].message.content or "")
    except Exception as exc:  # noqa: BLE001
        return tidy_answer(f"specialist error: {exc}")
