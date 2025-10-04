"""Payment model."""
from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import Column, Enum, String
from sqlmodel import Field, Relationship

from app.models.base import IDMixin, TimestampMixin
from app.models.enums import PaymentStatus

if TYPE_CHECKING:
    from app.models.gym import Gym
    from app.models.subscription import Subscription
    from app.models.user import User


class Payment(IDMixin, TimestampMixin, table=True):
    __tablename__ = "payments"

    user_id: int | None = Field(foreign_key="users.id", default=None, index=True)
    gym_id: int = Field(foreign_key="gyms.id", nullable=False, index=True)
    subscription_id: int | None = Field(foreign_key="subscriptions.id", default=None, index=True)

    stripe_invoice_id: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))
    stripe_payment_intent_id: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))

    amount_cents: int = Field(default=0, ge=0, sa_column_kwargs={"nullable": False})
    currency: str = Field(default="usd", sa_column=Column(String, nullable=False))
    status: PaymentStatus = Field(
        default=PaymentStatus.PENDING,
        sa_column=Column(
            Enum(PaymentStatus, name="payment_status", native_enum=True, validate_strings=True),
            nullable=False,
            index=True,
        ),
    )
    paid_at: datetime | None = Field(default=None)
    failure_code: str | None = Field(default=None, sa_column=Column(String, nullable=True))
    failure_message: str | None = Field(default=None, sa_column=Column(String, nullable=True))
    receipt_url: str | None = Field(default=None, sa_column=Column(String, nullable=True))

    user: "User" | None = Relationship(back_populates="payments")
    gym: "Gym" | None = Relationship(back_populates="payments")
    subscription: "Subscription" | None = Relationship(back_populates="payments")
