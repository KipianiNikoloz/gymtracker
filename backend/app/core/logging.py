"""Structured logging configuration."""
from __future__ import annotations

import logging
from logging.config import dictConfig

import structlog


def configure_logging(log_level: str = "INFO") -> None:
    """Configure standard logging and structlog for the application."""

    normalized_level = log_level.upper()
    numeric_level = logging.getLevelName(normalized_level)
    if isinstance(numeric_level, str):
        numeric_level = logging.INFO

    timestamper = structlog.processors.TimeStamper(fmt="iso")

    dictConfig(
        {
            "version": 1,
            "disable_existing_loggers": False,
            "formatters": {
                "plain": {
                    "format": "%(message)s",
                },
            },
            "handlers": {
                "default": {
                    "class": "logging.StreamHandler",
                    "formatter": "plain",
                }
            },
            "loggers": {
                "": {"handlers": ["default"], "level": numeric_level, "propagate": True}
            },
        }
    )

    structlog.configure(
        cache_logger_on_first_use=True,
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.add_log_level,
            timestamper,
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.dev.ConsoleRenderer(columns=None),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(numeric_level),
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
    )
