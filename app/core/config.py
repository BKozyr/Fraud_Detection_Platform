
from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Database
    database_url: SecretStr

    # Kafka
    kafka_bootstrap_servers: str = "localhost:9092"
    kafka_topic: str = "transactions_to_analyze"
    kafka_consumer_group: str = "fraud-workers"
    kafka_auto_offset_reset: str = "earliest"

@lru_cache
def get_settings() -> Settings:
    return Settings()
