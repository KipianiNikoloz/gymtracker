"""Versioned API router."""
from __future__ import annotations

from fastapi import APIRouter

from backend.app.api import system

router = APIRouter(prefix="/v1")
router.include_router(system.router, tags=["system"])
