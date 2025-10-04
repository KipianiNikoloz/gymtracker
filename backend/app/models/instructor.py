"""Instructor domain model."""
from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, List

from sqlalchemy import Column, String
from sqlmodel import Field, Relationship

from app.models.base import IDMixin, TimestampMixin

if TYPE_CHECKING:
    from app.models.gym import Gym
    from app.models.klass import ClassSession


class Instructor(IDMixin, TimestampMixin, table=True):
    __tablename__ = "instructors"

    gym_id: int = Field(foreign_key="gyms.id", nullable=False, index=True)
    name: str = Field(sa_column=Column(String, nullable=False))
    surname: str = Field(sa_column=Column(String, nullable=False))
    email: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))
    phone: str | None = Field(default=None, sa_column=Column(String, nullable=True, index=True))
    speciality: str | None = Field(default=None, sa_column=Column(String, nullable=True))
    birthday: date | None = Field(default=None)
    age: int | None = Field(default=None)

    gym: "Gym" | None = Relationship(back_populates="instructors")
    classes: List["ClassSession"] = Relationship(back_populates="instructor")
