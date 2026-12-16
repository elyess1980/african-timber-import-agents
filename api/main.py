"""FastAPI application."""

import os
from pathlib import Path
try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=False)
except Exception:  # noqa: BLE001
    pass

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.responses import JSONResponse

from api.middleware.correlation import CorrelationIdMiddleware
from api.middleware.rate_limit import RateLimitMiddleware
from api.middleware.auth import verify_api_key, get_user_keys
from api.routes.chat import router as chat_router
from api.routes.webhooks import router as webhook_router
from api.schemas.request_models import HealthResponse

app = FastAPI(title="african-timber-import-agent")
app.add_middleware(CorrelationIdMiddleware)
app.add_middleware(RateLimitMiddleware)
app.include_router(chat_router)
app.include_router(webhook_router)


def require_user(api_key: str | None = None) -> None:
    # FastAPI dependency handled in route; placeholder
    return None


@app.exception_handler(Exception)
async def unhandled_exception_handler(request, exc: Exception) -> JSONResponse:
    # No stack trace or internal detail is returned to the client.
    return JSONResponse(status_code=500, content={"detail": "internal error"})


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")
