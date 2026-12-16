"""Bounded tool loop for specialists."""

from __future__ import annotations

from typing import Any, Callable


def tool_loop(call_llm: Callable[[list[dict]], Any], tools: dict, max_iters: int = 5) -> str:
    messages: list[dict] = []
    seen_errors: set[str] = set()
    for _ in range(max_iters):
        resp = call_llm(messages)
        tool_calls = getattr(resp, "tool_calls", None) or []
        if not tool_calls:
            return getattr(resp, "content", "") or ""
        for tc in tool_calls:
            name = tc["name"] if isinstance(tc, dict) else tc.name
            args = tc["args"] if isinstance(tc, dict) else tc.args
            ALLOWED = set(tools)
            if name not in ALLOWED:
                raise ValueError(f"tool not allowed: {name}")
            try:
                result = tools[name](**args)
                messages.append({"role": "tool", "name": name, "content": str(result)})
            except Exception as exc:  # noqa: BLE001
                key = f"{name}:{exc}"
                if key in seen_errors:
                    return f"tool error repeated: {exc}"
                seen_errors.add(key)
                messages.append({"role": "tool", "name": name, "content": f"ERROR: {exc}"})
    return "max iterations reached"
