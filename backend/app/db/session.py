"""Database session and engine management."""
from __future__ import annotations

from contextlib import contextmanager
from typing import Iterator

from sqlalchemy.engine import URL
from sqlmodel import Session, SQLModel, create_engine

from app.core.config import get_settings


def _build_engine_url() -> str | URL:
    settings = get_settings()
    return settings.database_url


def get_engine(echo: bool | None = None):
    settings = get_settings()
    return create_engine(_build_engine_url(), echo=echo if echo is not None else settings.app_env == "local", pool_pre_ping=True)


engine = get_engine()


@contextmanager
def session_scope() -> Iterator[Session]:
    session = Session(engine)
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def init_db() -> None:
    SQLModel.metadata.create_all(engine)
