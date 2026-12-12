from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    api_key: str
    chat_model: str = "nvidia/nemotron-3-ultra-550b-a55b"
    chat_model_provider: str = "nvidia"
    embedding_model: str = "nvidia/nemotron-3.5-embed-1b"
    embedding_dimensions: int = 768
    database_url: str
    max_distance: float = 0.8

    model_config = SettingsConfigDict(
        env_file = BASE_DIR / ".env",
        case_sensitive = False,
        extra = "ignore"
    )

settings = Settings()