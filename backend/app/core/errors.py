"""Custom exception hierarchy and FastAPI handlers."""
from __future__ import annotations

from typing import Any

from fastapi import status
from fastapi.exceptions import HTTPException


class AppError(HTTPException):
    """Base exception for application specific errors."""

    def __init__(self, status_code: int, detail: Any) -> None:
        super().__init__(status_code=status_code, detail=detail)


class NotFoundError(AppError):
    def __init__(self, detail: Any = "Resource not found") -> None:
        super().__init__(status.HTTP_404_NOT_FOUND, detail)


class UnauthorizedError(AppError):
    def __init__(self, detail: Any = "Unauthorized") -> None:
        super().__init__(status.HTTP_401_UNAUTHORIZED, detail)


class ForbiddenError(AppError):
    def __init__(self, detail: Any = "Forbidden") -> None:
        super().__init__(status.HTTP_403_FORBIDDEN, detail)


class ConflictError(AppError):
    def __init__(self, detail: Any = "Conflict") -> None:
        super().__init__(status.HTTP_409_CONFLICT, detail)


class UnprocessableEntityError(AppError):
    def __init__(self, detail: Any = "Unprocessable entity") -> None:
        super().__init__(status.HTTP_422_UNPROCESSABLE_ENTITY, detail)


class ServiceIntegrationError(AppError):
    def __init__(self, detail: Any = "Upstream service integration failed") -> None:
        super().__init__(status.HTTP_502_BAD_GATEWAY, detail)
