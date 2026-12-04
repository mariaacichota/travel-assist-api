import time
import math
from collections import deque
from threading import Lock
from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

class LoginRateLimiter(BaseHTTPMiddleware):
    def __init__(self, app, limit=5, window=60):
        super().__init__(app)
        self.limit, self.window = limit, window
        self.attempts = {}
        self.lock = Lock()

    async def dispatch(self, request: Request, call_next):
        if request.method == 'POST' and request.url.path.rstrip('/') == '/auth/token':
            key = request.client.host if request.client else 'unknown'
            now = time.monotonic()
            with self.lock:
                for ip in list(self.attempts):
                    if self.attempts[ip][-1] <= now - self.window:
                        del self.attempts[ip]
                if key not in self.attempts and len(self.attempts) >= 10000:
                    return JSONResponse({'detail': 'Limite temporário de capacidade'}, 429, headers={'Retry-After': str(self.window)})
                queue = self.attempts.setdefault(key, deque())
                while queue and queue[0] <= now - self.window:
                    queue.popleft()
                if len(queue) >= self.limit:
                    return JSONResponse({'detail': 'Muitas tentativas'}, 429, headers={'Retry-After': str(max(1, math.ceil(self.window - (now - queue[0]))))})
                queue.append(now)
        return await call_next(request)

class SecurityHeaders(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)
        response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['Referrer-Policy'] = 'no-referrer'
        response.headers['Cache-Control'] = 'no-store'
        if request.url.path in {'/docs', '/docs/oauth2-redirect', '/redoc'}:
            # Exceção apenas para documentação local do FastAPI.
            response.headers['Content-Security-Policy'] = "default-src 'none'; script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data: https://fastapi.tiangolo.com; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
        else:
            response.headers['Content-Security-Policy'] = "default-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"
        return response
