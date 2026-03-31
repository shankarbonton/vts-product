"""
Audit logging middleware.
Captures all non-GET API requests (create, update, delete) and logs them
to the `log` table in the database.
Records: timestamp, method, path, status code, user, request body (truncated), duration.
"""
import time
import json
from datetime import datetime
from typing import Callable
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import StreamingResponse


class AuditLogMiddleware(BaseHTTPMiddleware):
    """
    Logs all mutating API calls (POST, PUT, PATCH, DELETE) to the log table.
    Skips GET requests, health checks, and the OpenAPI documentation paths.
    """

    SKIP_PATHS = {"/docs", "/redoc", "/openapi.json", "/api/v1/openapi.json"}
    LOG_METHODS = {"POST", "PUT", "PATCH", "DELETE"}

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        # Skip non-mutating requests and docs
        if request.method not in self.LOG_METHODS:
            return await call_next(request)
        if any(request.url.path.startswith(p) for p in self.SKIP_PATHS):
            return await call_next(request)

        start_time = time.time()

        # Capture request body (truncated to 2000 chars to avoid bloat)
        body_bytes = await request.body()
        try:
            body_str = body_bytes.decode("utf-8")[:2000]
        except Exception:
            body_str = ""

        # Rebuild request so body can still be read downstream
        async def receive():
            return {"type": "http.request", "body": body_bytes}

        request._receive = receive

        # Call the actual route
        response = await call_next(request)
        duration_ms = round((time.time() - start_time) * 1000)

        # Extract user identity from JWT if available (best-effort)
        user_info = "anonymous"
        auth_header = request.headers.get("Authorization", "")
        if auth_header.startswith("Bearer "):
            try:
                from jose import jwt
                from app.core.config import settings
                from app.core.security import ALGORITHM
                token = auth_header.split(" ")[1]
                payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
                user_info = f"user_id={payload.get('sub', '?')}"
            except Exception:
                pass

        # Write log asynchronously (fire-and-forget DB write)
        try:
            from app.db.session import AsyncSessionLocal
            from app.models.models import Log
            async with AsyncSessionLocal() as db:
                log_entry = Log(
                    timestamp=datetime.utcnow(),
                    level="INFO" if response.status_code < 400 else "ERROR",
                    message=(
                        f"{request.method} {request.url.path} "
                        f"[{response.status_code}] {duration_ms}ms | "
                        f"user={user_info} | body={body_str[:500]}"
                    ),
                    filename="audit_middleware",
                    func_name=request.method,
                    line_no=response.status_code,
                )
                db.add(log_entry)
                await db.commit()
        except Exception:
            pass  # Never let audit logging break the actual response

        return response
