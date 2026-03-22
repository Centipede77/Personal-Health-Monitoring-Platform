from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Personal Health Monitoring API"
    db_host: str = "postgres"
    db_port: int = 5432
    db_name: str = "health_platform"
    db_user: str = "health_user"
    db_password: str = "health_password"

    mqtt_host: str = "mosquitto"
    mqtt_port: int = 1883

    secret_key: str = "supersecretkey"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()