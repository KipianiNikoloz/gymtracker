"""Booking model."""
from __future__ import annotations

from datetime import UTC, datetime
from typing import TYPE_CHECKING

from sqlalchemy import UniqueConstraint
from sqlmodel import Field, Relationship

from app.models.base import IDMixin, TimestampMixin
from app.models.enums import BookingStatus

if TYPE_CHECKING:
    from app.models.klass import ClassSession
    from app.models.user import User


class Booking(IDMixin, TimestampMixin, table=True):
    __tablename__ = "bookings"
    __table_args__ = (UniqueConstraint("user_id", "class_id", name="uq_user_class_booking"),)

    user_id: int = Field(foreign_key="users.id", nullable=False, index=True)
    class_id: int = Field(foreign_key="classes.id", nullable=False, index=True)
    status: BookingStatus = Field(default=BookingStatus.BOOKED, nullable=False, index=True)
    booked_at: datetime = Field(default_factory=lambda: datetime.now(UTC), nullable=False)
    cancelled_at: datetime | None = Field(default=None)
    attended_at: datetime | None = Field(default=None)

    user: "User" | None = Relationship(back_populates="bookings")
    klass: "ClassSession" | None = Relationship(back_populates="bookings")
