from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "sqlite:///./dev.db"  # swap for Postgres URL later
    secret_key: str = "change-me-later"        # used for JWT signing, next module

    class Config:
        env_file = ".env"


settings = Settings()