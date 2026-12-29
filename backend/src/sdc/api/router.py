"""Aggregates all API route modules. Register new routers here."""

from fastapi import APIRouter

from sdc.api.routes import audit, breaks, health, proposals

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(breaks.router, tags=["breaks"])
api_router.include_router(proposals.router, tags=["proposals"])
api_router.include_router(audit.router, tags=["audit"])
