from functools import lru_cache
from pydantic import BaseModel
from pydantic_settings import BaseSettings

class DbSettings(BaseModel):
    host: str = "localhost"
    port: int = 5432
    name: str
    user: str
    password: str

""""
    Pydantic_settings will transform env vars into python variables from env
"""
class Settings(BaseSettings):
    db: DbSettings

    class Config:
        env_nested_delimiter = "_"


@lru_cache
def get_settings() -> Settings:
    return Settings()