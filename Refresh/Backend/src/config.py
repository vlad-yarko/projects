from pydantic_settings import BaseSettings, SettingsConfigDict

import pathlib
import os
from typing import ClassVar

BASE_DIR = pathlib.Path(__file__).parent


class Settings(BaseSettings):
    DB: str

    model_config = SettingsConfigDict(env_file='.env')

    PRIVATE_KEY: ClassVar[str] = (BASE_DIR / 'keys/private_key.pem').read_text()
    PUBLIC_KEY: ClassVar[str] = (BASE_DIR / 'keys/public_key.pem').read_text()


settings = Settings()
