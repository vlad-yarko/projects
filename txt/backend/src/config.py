from pydantic_settings import SettingsConfigDict, BaseSettings


class Settings(BaseSettings):
    SECRET_KEY: str

    model_config = SettingsConfigDict(env_file='.env')


settings = Settings()
