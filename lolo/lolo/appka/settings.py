from pydantic import BaseSettings, Field
from typing import List


class Settings(BaseSettings):
    # URL для підключення до бази даних (повний рядок)
    sqlalchemy_database_url: str = Field(..., env="SQLALCHEMY_DATABASE_URL")


    # Налаштування JWT
    secret_key: str = Field(..., env="SECRET_KEY")
    algorithm: str = Field("HS256", env="ALGORITHM")
    access_token_expire_minutes: int = Field(30, env="ACCESS_TOKEN_EXPIRE_MINUTES")


    # Налаштування CSRF
    csrf_secret_key: str = Field(..., env="CSRF_SECRET_KEY")
    csrf_token_lifetime: int = Field(3600, env="CSRF_TOKEN_LIFETIME")


    # Налаштування Email
    mail_username: str = Field(..., env="MAIL_USERNAME")
    mail_password: str = Field(..., env="MAIL_PASSWORD")
    mail_from: str = Field(..., env="MAIL_FROM")
    mail_port: int = Field(587, env="MAIL_PORT")
    mail_server: str = Field(..., env="MAIL_SERVER")


    # Безпека та оточення
    allowed_hosts: List[str] = Field(default_factory=lambda: ["localhost", "127.0.0.1"], env="ALLOWED_HOSTS")
    debug_mode: bool = Field(False, env="DEBUG_MODE")
    secure_cookies: bool = Field(True, env="SECURE_COOKIES")
    cors_origins: List[str] = Field(default_factory=lambda: ["http://localhost:3000", "http://localhost:8080"], env="CORS_ORIGINS")


    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        # Роздільник для списків у змінних оточення, наприклад ALLOWED_HOSTS="localhost,127.0.0.1"
        env_nested_delimiter = ","


settings = Settings()
