from pydantic import PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    DATABASE_URL: PostgresDsn

    @property
    def db_url(self) -> PostgresDsn:
        return self.DATABASE_URL

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Config()
