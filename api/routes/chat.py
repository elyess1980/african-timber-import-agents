"""Chat route."""

from fastapi import APIRouter, Header, HTTPException

from api.middleware.auth import get_user_keys, verify_api_key
from api.schemas.request_models import ChatRequest, ChatResponse
from governance.guardrails.safety import guard_input, tidy_answer
from orchestration.supervisor import decide
from orchestration.specialists import eudr_compliance, supplier_match, logistics, pricing

SPECIALISTS = {
    "eudr_compliance": eudr_compliance.handle,
    "supplier_match": supplier_match.handle,
    "logistics": logistics.handle,
    "pricing": pricing.handle,
}

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, x_api_key: str | None = Header(default=None)) -> ChatResponse:
    keys = get_user_keys()
    if not keys:
        raise HTTPException(status_code=503, detail="auth not configured")
    if not x_api_key or not verify_api_key(x_api_key, keys):
        raise HTTPException(status_code=401, detail="invalid api key")
    text, warnings = guard_input(req.message)
    agent = decide(text)
    fn = SPECIALISTS.get(agent, eudr_compliance.handle)
    answer = fn(text, "user")
    answer = tidy_answer(answer)
    return ChatResponse(answer=answer, citations=[], session_id=req.session_id)
