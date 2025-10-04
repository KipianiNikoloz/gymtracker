"""Role-based access control helpers."""
from __future__ import annotations

from dataclasses import dataclass

from fastapi import Depends, HTTPException, Security, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.config import Settings, get_settings
from app.core.security import TokenPayload, decode_token


@dataclass
class Principal:
    subject: str
    subject_type: str
    roles: tuple[str, ...]
    scopes: tuple[str, ...]
    gym_id: str | None

    def has_role(self, role: str) -> bool:
        return role in self.roles

    def has_scope(self, scope: str) -> bool:
        return scope in self.scopes


oauth2_scheme = HTTPBearer(auto_error=False)


async def get_current_principal(
    credentials: HTTPAuthorizationCredentials | None = Security(oauth2_scheme),
    settings: Settings = Depends(get_settings),
) -> Principal:
    if credentials is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing credentials")

    payload = decode_token(credentials.credentials, settings)
    _validate_payload(payload)
    return Principal(
        subject=payload["sub"],
        subject_type=payload["sub_type"],
        roles=tuple(payload.get("roles", [])),
        scopes=tuple(payload.get("scopes", [])),
        gym_id=payload.get("gym_id"),
    )


def _validate_payload(payload: TokenPayload) -> None:
    required_keys = {"sub", "sub_type", "exp"}
    if any(key not in payload for key in required_keys):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")


async def require_user(principal: Principal = Depends(get_current_principal)) -> Principal:
    if principal.subject_type != "user":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User role required")
    return principal


async def require_gym_admin(principal: Principal = Depends(get_current_principal)) -> Principal:
    if principal.subject_type != "gym":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Gym admin role required")
    return principal


async def require_gym_scope(
    gym_id: str,
    principal: Principal = Depends(require_gym_admin),
) -> Principal:
    if principal.gym_id != gym_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Gym scope mismatch")
    return principal
