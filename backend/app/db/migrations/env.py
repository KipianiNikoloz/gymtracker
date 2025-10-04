"""Alembic environment configuration."""
from __future__ import annotations

import sys
from logging.config import fileConfig
from pathlib import Path

from alembic import context
from sqlalchemy import engine_from_config, pool
from sqlalchemy.engine import make_url
from sqlmodel import SQLModel

PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from app.core.config import get_settings  # noqa: E402
from app.db import base  # noqa: F401,E402  # ensures models are imported

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

settings = get_settings()
database_url = settings.database_url
config.set_main_option("sqlalchemy.url", database_url)

target_metadata = SQLModel.metadata
is_sqlite = make_url(database_url).get_backend_name().startswith("sqlite")


def _configure_context(connection=None) -> None:
    configure_kwargs = {
        "target_metadata": target_metadata,
        "compare_type": True,
        "compare_server_default": True,
        "render_as_batch": is_sqlite,
    }
    if connection is None:
        context.configure(url=database_url, literal_binds=True, **configure_kwargs)
    else:
        context.configure(connection=connection, **configure_kwargs)


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""

    _configure_context()

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""

    connectable = engine_from_config(
        {"sqlalchemy.url": database_url},
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        _configure_context(connection=connection)

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
