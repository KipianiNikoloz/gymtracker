"""Association models."""
from __future__ import annotations

from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlmodel import Field, Relationship

from app.models.base import IDMixin, TimestampMixin

if TYPE_CHECKING:
    from app.models.gym import Gym
    from app.models.user import User


class UserGymMembership(IDMixin, TimestampMixin, table=True):
    __tablename__ = "user_gym_memberships"

    user_id: int = Field(foreign_key="users.id", nullable=False, index=True)
    gym_id: int = Field(foreign_key="gyms.id", nullable=False, index=True)
    joined_at: datetime = Field(default_factory=lambda: datetime.now(UTC), nullable=False)
    left_at: datetime | None = Field(default=None)
    is_active: bool = Field(default=True, nullable=False)

    user: "User" | None = Relationship(back_populates="gym_memberships")
    gym: "Gym" | None = Relationship(back_populates="memberships")
