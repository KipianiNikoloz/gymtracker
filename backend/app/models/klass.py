"""Class session model."""
from __future__ import annotations

from datetime import UTC, datetime
from typing import TYPE_CHECKING, List

from sqlalchemy import Column, Enum, String, UniqueConstraint
from sqlmodel import Field, Relationship

from app.models.base import IDMixin, TimestampMixin
from app.models.enums import ClassType

if TYPE_CHECKING:
    from app.models.booking import Booking
    from app.models.gym import Gym
    from app.models.instructor import Instructor


class ClassSession(IDMixin, TimestampMixin, table=True):
    __tablename__ = "classes"
    __table_args__ = (UniqueConstraint("instructor_id", "start_time", name="uq_instructor_start"),)

    gym_id: int = Field(foreign_key="gyms.id", nullable=False, index=True)
    instructor_id: int | None = Field(foreign_key="instructors.id", default=None, index=True)
    type: ClassType = Field(
        default=ClassType.OTHER,
        sa_column=Column(
            Enum(ClassType, name="class_type", native_enum=True, validate_strings=True),
            nullable=False,
        ),
    )
    description: str | None = Field(default=None, sa_column=Column(String, nullable=True))
    capacity: int = Field(default=1, ge=1, sa_column_kwargs={"nullable": False})
    start_time: datetime = Field(nullable=False, index=True)
    end_time: datetime = Field(nullable=False, index=True)
    location: str | None = Field(default=None, sa_column=Column(String, nullable=True))

    gym: "Gym" | None = Relationship(back_populates="classes")
    instructor: "Instructor" | None = Relationship(back_populates="classes")
    bookings: List["Booking"] = Relationship(back_populates="klass")

    def is_active(self, reference: datetime | None = None) -> bool:
        reference = reference or datetime.now(UTC)
        return self.start_time <= reference <= self.end_time
