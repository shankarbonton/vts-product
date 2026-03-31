from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.audit_middleware import AuditLogMiddleware
from app.api.api_v1.api import api_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    description=(
        "**VTS Platform API** — Enterprise Vehicle Tracking System.\n\n"
        "## Authentication\n"
        "1. Create a user via `POST /api/v1/users/`\n"
        "2. Login via `POST /api/v1/users/login` to get a Bearer token\n"
        "3. Click **Authorize** above and enter: `Bearer <your_token>`\n\n"
        "## Multi-tenancy\n"
        "Each tenant's data is fully isolated in their own database. "
        "The `tenant_id` is embedded in the JWT and resolved automatically."
    ),
    version="2.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS — allow all origins (tighten in production with specific origins)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Audit logging — logs all POST/PUT/PATCH/DELETE to the log table
app.add_middleware(AuditLogMiddleware)

app.include_router(api_router, prefix=settings.API_V1_STR)
