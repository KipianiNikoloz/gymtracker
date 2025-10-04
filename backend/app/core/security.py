"""Security utilities: password hashing, JWT handling, scopes."""
from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any, Literal, TypedDict

import jwt
from passlib.context import CryptContext

from app.core.config import Settings


pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

TokenSubjectType = Literal["user", "gym"]


class TokenPayload(TypedDict, total=False):
    sub: str
    sub_type: TokenSubjectType
    exp: int
    scopes: list[str]
    roles: list[str]
    gym_id: str | None
    token_type: Literal["access", "refresh"]


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def _encode_token(payload: TokenPayload, settings: Settings) -> str:
    secret = settings.jwt_secret_key.get_secret_value()
    algorithm = settings.jwt_algorithm
    return jwt.encode(payload, secret, algorithm=algorithm)


def _build_expiry(ttl: timedelta) -> int:
    expires = datetime.now(tz=UTC) + ttl
    return int(expires.timestamp())


def create_access_token(
    *,
    settings: Settings,
    subject: str,
    subject_type: TokenSubjectType,
    scopes: list[str] | None = None,
    roles: list[str] | None = None,
    gym_id: str | None = None,
    extra_claims: dict[str, Any] | None = None,
) -> str:
    ttl = timedelta(minutes=settings.access_token_ttl_minutes)
    payload: TokenPayload = {
        "sub": subject,
        "sub_type": subject_type,
        "exp": _build_expiry(ttl),
        "scopes": scopes or [],
        "roles": roles or [],
        "gym_id": gym_id,
        "token_type": "access",
    }
    if extra_claims:
        payload.update(extra_claims)
    return _encode_token(payload, settings)


def create_refresh_token(
    *,
    settings: Settings,
    subject: str,
    subject_type: TokenSubjectType,
    extra_claims: dict[str, Any] | None = None,
) -> str:
    ttl = timedelta(days=settings.refresh_token_ttl_days)
    payload: TokenPayload = {
        "sub": subject,
        "sub_type": subject_type,
        "exp": _build_expiry(ttl),
        "token_type": "refresh",
    }
    if extra_claims:
        payload.update(extra_claims)
    return _encode_token(payload, settings)


def decode_token(token: str, settings: Settings) -> TokenPayload:
    secret = settings.jwt_secret_key.get_secret_value()
    algorithm = settings.jwt_algorithm
    decoded: TokenPayload = jwt.decode(token, secret, algorithms=[algorithm])
    return decoded
