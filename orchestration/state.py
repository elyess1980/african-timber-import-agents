"""LangGraph state definitions."""

from __future__ import annotations

from typing import Any, TypedDict


class TurnResult(TypedDict, total=False):
    """Result of one turn; internal_error holds a non-user-facing note."""

    answer: str
    citations: list[str]
    internal_error: str | None


class AgentState(TypedDict, total=False):
    user_id: str
    session_id: str
    messages: list[dict[str, Any]]
    intent: str
    next_agent: str
    user_input: str
    answer: str
    requires_approval: bool
    turn_result: TurnResult
    retrieved: list[dict[str, Any]]
    tool_calls: list[dict[str, Any]]
    iterations: int
    approved: bool
