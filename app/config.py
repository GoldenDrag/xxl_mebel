import os

from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv

load_dotenv("../.env")



class ConfigBase(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", extra="ignore"
    )



class DatabaseConfig(ConfigBase):
    model_config = SettingsConfigDict(env_prefix="DATABASE_")

    URI: str
    USER: str
    PASSWORD: str
    HOST: str
    PORT: str
    NAME: str

    @property
    def url(self):
        return f"{self.URI}://{self.USER}:{self.PASSWORD}" \
               f"@{self.HOST}:{self.PORT}/{self.NAME}"
    
    @classmethod
    def load(cls) -> "DatabaseConfig":
        return cls()

database_settings = DatabaseConfig.load()
