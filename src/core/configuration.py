from functools import lru_cache
from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class DbSettings(BaseModel):
    host: str = "localhost"
    port: int = 5432
    name: str
    user: str
    password: str


class SecuritySettings(BaseModel):
    secret: str


""""
    Pydantic_settings will transform env vars into python variables from env
"""


class Settings(BaseSettings):
    app_name: str = "fastapi-crud-lab"
    db: DbSettings
    security: SecuritySettings

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", env_nested_delimiter="_"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
