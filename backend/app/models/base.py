"""Common SQLModel mixins for GymTracker."""
from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import text
from sqlmodel import Field, SQLModel


class IDMixin(SQLModel):
    id: int | None = Field(default=None, primary_key=True)


class TimestampMixin(SQLModel):
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        sa_column_kwargs={"nullable": False, "server_default": text("CURRENT_TIMESTAMP")},
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        sa_column_kwargs={
            "nullable": False,
            "server_default": text("CURRENT_TIMESTAMP"),
            "server_onupdate": text("CURRENT_TIMESTAMP"),
        },
    )


class SoftDeleteMixin(SQLModel):
    deleted_at: datetime | None = Field(default=None, sa_column_kwargs={"nullable": True})
