from dotenv import load_dotenv, find_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict


load_dotenv(find_dotenv())


class Settings(BaseSettings):

    API_HASH: str
    API_ID: str
    
    BOT_TOKEN: str

    model_config = SettingsConfigDict(env_file='.env')


settings = Settings()
