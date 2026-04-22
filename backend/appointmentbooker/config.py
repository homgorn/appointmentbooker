"""Application configuration."""
from functools import lru_cache
from typing import Any

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="AB_",
        extra="ignore",
    )

    # App
    app_name: str = "AppointmentBooker AI"
    app_version: str = "0.1.0"
    debug: bool = False
    environment: str = "development"  # development, staging, production

    # Security
    secret_key: str = Field(default="changeme-in-production")
    allowed_hosts: list[str] = ["localhost", "127.0.0.1", ".appointmentbooker.ai"]
    cors_origins: list[str] = ["http://localhost:3000", "http://localhost:5173"]

    # Database
    database_url: str = Field(default="sqlite+aiosqlite:///./data/db.sqlite3")
    database_pool_size: int = 10
    database_echo: bool = False

    # Redis / Cache
    redis_url: str = Field(default="redis://localhost:6379/0")
    cache_ttl: int = 300  # seconds

    # Auth
    authjwt_secret_key: str = Field(default="changeme-jwt-secret")
    authjwt_algorithm: str = "HS256"
    authjwt_access_token_expire_minutes: int = 60 * 24 * 7  # 7 days
    authjwt_refresh_token_expire_minutes: int = 60 * 24 * 30  # 30 days

    # API Keys (for external services)
    openrouter_api_key: str | None = Field(default=None)
    twilio_account_sid: str | None = Field(default=None)
    twilio_auth_token: str | None = Field(default=None)
    twilio_phone_number: str | None = Field(default=None)
    google_client_id: str | None = Field(default=None)
    google_client_secret: str | None = Field(default=None)
    stripe_secret_key: str | None = Field(default=None)
    stripe_webhook_secret: str | None = Field(default=None)
    resend_api_key: str | None = Field(default=None)
    sentry_dsn: str | None = Field(default=None)

    # Feature flags
    enable_tracer: bool = True
    tracer_confidence_threshold: float = 0.95
    enable_voice_fallback: bool = True
    enable_voicemail_fallback: bool = True
    enable_sms_confirmation: bool = True
    enable_call_recording: bool = True
    recording_retention_days: int = 90

    # Limits
    max_calls_per_customer: int = 1000
    max_call_duration_seconds: int = 600  # 10 minutes
    max_bookings_per_day: int = 20

    # Pricing
    solo_setup_fee: int = 497
    solo_monthly_fee: int = 67
    solo_included_calls: int = 75
    team_setup_fee: int = 797
    team_monthly_fee: int = 147
    team_included_calls: int = 200
    agency_setup_fee: int = 1497
    agency_monthly_fee: int = 297
    overage_per_call: int = 50  # cents

    # Business
    support_email: str = "support@appointmentbooker.ai"
    business_hours: str = "Mon-Fri 9am-6pm EST"

    # Rate limiting
    rate_limit_per_minute: int = 60
    rate_limit_per_hour: int = 1000

    @property
    def is_production(self) -> bool:
        return self.environment == "production"

    @property
    def is_development(self) -> bool:
        return self.environment == "development"


@lru_cache
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()