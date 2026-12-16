import time
from collections import defaultdict
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse


class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, max_requests: int = 60, window_seconds: int = 60):
        super().__init__(app)
        self.max_requests = max_requests
        self.window = window_seconds
        self.hits = defaultdict(list)

    async def dispatch(self, request, call_next):
        client = request.client.host if request.client else "unknown"
        now = time.time()
        window_start = now - self.window
        self.hits[client] = [t for t in self.hits[client] if t > window_start]
        if len(self.hits[client]) >= self.max_requests:
            return JSONResponse({"error": "rate limit exceeded"}, status_code=429)
        self.hits[client].append(now)
        return await call_next(request)
