"""User domain model."""
from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, List

from pydantic import EmailStr
from sqlalchemy import Column, String
from sqlmodel import Field, Relationship

from app.models.base import IDMixin, SoftDeleteMixin, TimestampMixin

if TYPE_CHECKING:
    from app.models.association import UserGymMembership
    from app.models.booking import Booking
    from app.models.payment import Payment
    from app.models.refresh_token import RefreshToken
    from app.models.subscription import Subscription


class User(IDMixin, TimestampMixin, SoftDeleteMixin, table=True):
    __tablename__ = "users"

    email: EmailStr = Field(sa_column=Column(String, unique=True, nullable=False, index=True))
    hashed_password: str = Field(sa_column=Column(String, nullable=False))
    name: str = Field(default="", sa_column=Column(String, nullable=False))
    surname: str = Field(default="", sa_column=Column(String, nullable=False))
    birthday: date | None = Field(default=None)
    age: int | None = Field(default=None, index=True)
    phone: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))

    weight: float | None = Field(default=None)
    height: float | None = Field(default=None)
    body_fat_pct: float | None = Field(default=None)
    lean_mass: float | None = Field(default=None)
    bone_mass: float | None = Field(default=None)
    bmi: float | None = Field(default=None)

    is_active: bool = Field(default=True, sa_column_kwargs={"nullable": False})

    subscriptions: List["Subscription"] = Relationship(back_populates="user")
    bookings: List["Booking"] = Relationship(back_populates="user")
    payments: List["Payment"] = Relationship(back_populates="user")
    gym_memberships: List["UserGymMembership"] = Relationship(back_populates="user")
    refresh_tokens: List["RefreshToken"] = Relationship(back_populates="user")
