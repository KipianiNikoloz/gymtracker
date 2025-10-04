"""Gym domain model."""
from __future__ import annotations

from typing import TYPE_CHECKING, List

from pydantic import EmailStr
from sqlalchemy import Column, Enum, String
from sqlmodel import Field, Relationship

from app.models.base import IDMixin, SoftDeleteMixin, TimestampMixin
from app.models.enums import GymType

if TYPE_CHECKING:
    from app.models.association import UserGymMembership
    from app.models.instructor import Instructor
    from app.models.klass import ClassSession
    from app.models.payment import Payment
    from app.models.subscription import Subscription
    from app.models.subscription_plan import SubscriptionPlan


class Gym(IDMixin, TimestampMixin, SoftDeleteMixin, table=True):
    __tablename__ = "gyms"

    name: str = Field(sa_column=Column(String, nullable=False))
    email: EmailStr = Field(sa_column=Column(String, unique=True, nullable=False, index=True))
    hashed_password: str = Field(sa_column=Column(String, nullable=False))
    phone: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))
    type: GymType = Field(
        default=GymType.OTHER,
        sa_column=Column(
            Enum(GymType, name="gym_type", native_enum=True, validate_strings=True),
            nullable=False,
        ),
    )

    address1: str | None = Field(default=None, sa_column=Column(String, nullable=True))
    address2: str | None = Field(default=None, sa_column=Column(String, nullable=True))
    city: str | None = Field(default=None, sa_column=Column(String, nullable=True))
    state: str | None = Field(default=None, sa_column=Column(String, nullable=True))
    postal_code: str | None = Field(default=None, sa_column=Column(String, nullable=True))
    country: str | None = Field(default=None, sa_column=Column(String, nullable=True))

    stripe_account_id: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))

    is_active: bool = Field(default=True, sa_column_kwargs={"nullable": False})

    instructors: List["Instructor"] = Relationship(back_populates="gym")
    classes: List["ClassSession"] = Relationship(back_populates="gym")
    plans: List["SubscriptionPlan"] = Relationship(back_populates="gym")
    subscriptions: List["Subscription"] = Relationship(back_populates="gym")
    payments: List["Payment"] = Relationship(back_populates="gym")
    memberships: List["UserGymMembership"] = Relationship(back_populates="gym")
