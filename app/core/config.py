from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "FastAPI RBAC Advanced"
    API_STR: str = "/api"
    DEBUG: bool = True

    SECRET_KEY: str = "what do you believe ? I change it in my .env"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    SQLITE_DB: str = "app.db"
    SQLALCHEMY_DATABASE_URI: str | None = None

    SU_NAME: str = "Superuser_name"
    SU_PASSWORD: str = "Superuser_password"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def database_uri(self) -> str:
        if self.SQLALCHEMY_DATABASE_URI:
            return self.SQLALCHEMY_DATABASE_URI
        return f"sqlite:///./{self.SQLITE_DB}"

settings = Settings()