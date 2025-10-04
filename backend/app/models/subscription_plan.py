"""Subscription plan model."""
from __future__ import annotations

from typing import Any

from sqlalchemy import Column, Enum, String, text
from sqlalchemy.dialects.postgresql import ARRAY, JSONB
from sqlmodel import Field, Relationship

from app.models.base import IDMixin, TimestampMixin
from app.models.enums import ClassType, PlanPeriodUnit


class SubscriptionPlan(IDMixin, TimestampMixin, table=True):
    __tablename__ = "subscription_plans"

    gym_id: int = Field(foreign_key="gyms.id", nullable=False, index=True)
    name: str = Field(sa_column=Column(String, nullable=False))
    description: str | None = Field(default=None, sa_column=Column(String, nullable=True))
    amount_cents: int = Field(default=0, ge=0, sa_column_kwargs={"nullable": False})
    currency: str = Field(default="usd", sa_column=Column(String, nullable=False))
    period_unit: PlanPeriodUnit = Field(
        default=PlanPeriodUnit.MONTH,
        sa_column=Column(
            Enum(PlanPeriodUnit, name="plan_period_unit", native_enum=True, validate_strings=True),
            nullable=False,
        ),
    )
    class_limit_per_period: int | None = Field(default=None, ge=0)
    allowed_class_types: list[ClassType] | None = Field(
        default=None,
        sa_column=Column(
            ARRAY(Enum(ClassType, name="class_type", native_enum=True, validate_strings=True)),
            nullable=True,
        ),
    )
    access_modifiers: dict[str, Any] = Field(
        default_factory=dict,
        sa_column=Column(JSONB, nullable=False, server_default=text("'{}'::jsonb")),
    )
    is_active: bool = Field(default=True, sa_column_kwargs={"nullable": False})

    stripe_product_id: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))
    stripe_price_id: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))

    gym: "Gym" | None = Relationship(back_populates="plans")
    subscriptions: list["Subscription"] = Relationship(back_populates="plan")
