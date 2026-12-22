from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_host: str = "localhost"
    postgres_port: int = 5432

    # chatbot (support model already deployed behind a REST API)
    chatbot_api_url: str = "https://api.anthropic.com/v1/messages"
    chatbot_api_key: str = ""
    chatbot_model: str = "claude-opus-5-5"
    chatbot_timeout: float = 60.0


settings = Settings()
