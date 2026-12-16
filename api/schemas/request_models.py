"""Request/response schemas (Pydantic v2, strict)."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class ChatRequest(StrictModel):
    message: str = Field(..., min_length=1, max_length=4000)
    session_id: str | None = None


class ChatResponse(StrictModel):
    answer: str
    citations: list[str] = Field(default_factory=list)
    session_id: str | None = None


class HealthResponse(StrictModel):
    status: str = "ok"
