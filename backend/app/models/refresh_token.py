"""Refresh token persistence model."""
from __future__ import annotations

from datetime import UTC, datetime
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import Column, Enum, ForeignKey, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID as PGUUID
from sqlmodel import Field, Relationship

from app.models.base import IDMixin, TimestampMixin
from app.models.enums import TokenSubjectType

if TYPE_CHECKING:
    from app.models.gym import Gym
    from app.models.user import User


class RefreshToken(IDMixin, TimestampMixin, table=True):
    __tablename__ = "refresh_tokens"
    __table_args__ = (
        UniqueConstraint("jwt_id", name="uq_refresh_tokens_jwt_id"),
    )

    token_id: UUID = Field(
        default_factory=uuid4,
        sa_column=Column(PGUUID(as_uuid=True), unique=True, nullable=False, index=True),
    )
    jwt_id: str = Field(sa_column=Column(String(64), nullable=False))
    token_hash: str = Field(sa_column=Column(String, nullable=False))
    subject_type: TokenSubjectType = Field(
        sa_column=Column(
            Enum(TokenSubjectType, name="refresh_token_subject_type"),
            nullable=False,
        )
    )
    user_id: int | None = Field(default=None, foreign_key="users.id", index=True)
    gym_id: int | None = Field(default=None, foreign_key="gyms.id", index=True)
    issued_at: datetime = Field(default_factory=lambda: datetime.now(UTC), nullable=False)
    expires_at: datetime = Field(nullable=False, index=True)
    revoked_at: datetime | None = Field(default=None)

    user: "User" | None = Relationship(back_populates="refresh_tokens")
    gym: "Gym" | None = Relationship(back_populates="refresh_tokens")
