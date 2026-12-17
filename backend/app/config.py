from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration. Secrets come from the environment, never from source."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    groq_api_key: str | None = None
    hindsight_api_key: str | None = None
    hindsight_base_url: str = "https://api.hindsight.ai"
    hindsight_bank_id: str = "sentinelmind-incidents"
    groq_model: str = "llama-3.3-70b-versatile"
    database_path: str = "backend/data/incidents.sqlite"
    log_level: str = "INFO"
    cors_origins: str = "http://localhost:5173"
    cors_origin_regex: str = Field(
        default=(
            r"https://([a-zA-Z0-9-]+\.)*lovable\.app"
            r"|https://([a-zA-Z0-9-]+\.)*lovableproject\.com"
        )
    )

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
