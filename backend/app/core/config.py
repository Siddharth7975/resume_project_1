
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):

    app_name: str = "AI Career Intelligence"
    app_env: str = "development"
    debug: bool = True
    gemini_model : str = "gemini 3.5 flash-lite"

    database_url: str = ""

    gemini_api_key: str = ""

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
