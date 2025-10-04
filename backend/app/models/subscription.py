"""Subscription model."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING, List

from sqlalchemy import Column, Enum, String
from sqlmodel import Field, Relationship

from app.models.base import IDMixin, TimestampMixin
from app.models.enums import SubscriptionStatus

if TYPE_CHECKING:
    from app.models.gym import Gym
    from app.models.payment import Payment
    from app.models.subscription_plan import SubscriptionPlan
    from app.models.user import User


class Subscription(IDMixin, TimestampMixin, table=True):
    __tablename__ = "subscriptions"

    user_id: int = Field(foreign_key="users.id", nullable=False, index=True)
    gym_id: int = Field(foreign_key="gyms.id", nullable=False, index=True)
    plan_id: int = Field(foreign_key="subscription_plans.id", nullable=False, index=True)
    status: SubscriptionStatus = Field(
        default=SubscriptionStatus.INCOMPLETE,
        sa_column=Column(
            Enum(SubscriptionStatus, name="subscription_status", native_enum=True, validate_strings=True),
            nullable=False,
            index=True,
        ),
    )
    current_period_start: datetime | None = Field(default=None, index=True)
    current_period_end: datetime | None = Field(default=None, index=True)
    cancel_at_period_end: bool = Field(default=False, sa_column_kwargs={"nullable": False})
    paused_at: datetime | None = Field(default=None)
    trial_end: datetime | None = Field(default=None)
    period_usage_count: int = Field(default=0, sa_column_kwargs={"nullable": False})

    stripe_customer_id: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))
    stripe_subscription_id: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))
    stripe_subscription_item_id: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))

    user: "User" | None = Relationship(back_populates="subscriptions")
    gym: "Gym" | None = Relationship(back_populates="subscriptions")
    plan: "SubscriptionPlan" | None = Relationship(back_populates="subscriptions")
    payments: List["Payment"] = Relationship(back_populates="subscription")
