"""Application configuration via Pydantic settings."""
from __future__ import annotations

from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


Environment = Literal["local", "test", "staging", "production"]


class Settings(BaseSettings):
    """Central application settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "GymTracker API"
    app_env: Environment = "local"
    app_version: str = "0.1.0"
    log_level: str = "INFO"

    database_url: str = Field(default="sqlite+aiosqlite:///./gymtracker.db", alias="DATABASE_URL")

    jwt_secret_key: SecretStr = Field(default=SecretStr("change-me"), alias="JWT_SECRET")
    jwt_algorithm: str = Field(default="HS256", alias="JWT_ALG")
    access_token_ttl_minutes: int = Field(default=15, alias="ACCESS_TTL_MIN")
    refresh_token_ttl_days: int = Field(default=7, alias="REFRESH_TTL_DAYS")

    stripe_secret_key: SecretStr = Field(default=SecretStr(""), alias="STRIPE_SECRET_KEY")
    stripe_webhook_secret: SecretStr = Field(default=SecretStr(""), alias="STRIPE_WEBHOOK_SECRET")

    cors_origins: list[str] = Field(default_factory=list, alias="CORS_ORIGINS")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached settings instance."""

    return Settings()
