"""Settings from environment variables (prefix ``SDC_``) or a ``.env`` file."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# backend/src/sdc/config.py -> repository root
REPO_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SDC_", env_file=".env", extra="ignore")

    app_name: str = "Settlement Desk Copilot API"
    debug: bool = False
    api_prefix: str = "/api"
    cors_origins: list[str] = ["http://localhost:5173"]
    host: str = "127.0.0.1"
    port: int = 8000

    # Synthetic data only. Point this at the data pack when it arrives (Appendix B).
    data_dir: Path = REPO_ROOT / "data"

    # Used from increments 1.0 / 2.1. Credentials come from the sandbox role, never from here.
    aws_region: str | None = None
    bedrock_model_id: str | None = None


@lru_cache
def get_settings() -> Settings:
    return Settings()
