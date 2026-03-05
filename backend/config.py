from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional, List
from functools import lru_cache


class Settings(BaseSettings):
    environment: str = Field("development", env="ENVIRONMENT")
    log_level: str = Field("INFO", env="LOG_LEVEL")
    secret_key: str = Field("change_me", env="SECRET_KEY")
    api_host: str = Field("0.0.0.0", env="API_HOST")
    api_port: int = Field(8000, env="API_PORT")
    cors_origins: str = Field("http://localhost:3000", env="CORS_ORIGINS")

    neo4j_uri: str = Field("bolt://localhost:7687", env="NEO4J_URI")
    neo4j_user: str = Field("neo4j", env="NEO4J_USER")
    neo4j_password: str = Field("drishti_password", env="NEO4J_PASSWORD")
    postgres_url: str = Field("postgresql://drishti:drishti123@localhost:5432/drishti", env="POSTGRES_URL")
    redis_url: str = Field("redis://localhost:6379", env="REDIS_URL")

    gdelt_base_url: str = Field("http://api.gdeltproject.org/api/v2", env="GDELT_BASE_URL")
    nasa_power_url: str = Field("https://power.larc.nasa.gov/api/temporal/daily/point", env="NASA_POWER_URL")

    newsapi_key: Optional[str] = Field(None, env="NEWSAPI_KEY")
    nasa_firms_key: Optional[str] = Field(None, env="NASA_FIRMS_KEY")
    marinetraffic_key: Optional[str] = Field(None, env="MARINETRAFFIC_KEY")
    sentinel_user: Optional[str] = Field(None, env="SENTINEL_USER")
    sentinel_pass: Optional[str] = Field(None, env="SENTINEL_PASS")
    eia_api_key: Optional[str] = Field(None, env="EIA_API_KEY")
    alpha_vantage_key: Optional[str] = Field(None, env="ALPHA_VANTAGE_KEY")

    reddit_client_id: Optional[str] = Field(None, env="REDDIT_CLIENT_ID")
    reddit_client_secret: Optional[str] = Field(None, env="REDDIT_CLIENT_SECRET")
    reddit_user_agent: str = Field("DRISHTI/5.3", env="REDDIT_USER_AGENT")
    telegram_api_id: Optional[str] = Field(None, env="TELEGRAM_API_ID")
    telegram_api_hash: Optional[str] = Field(None, env="TELEGRAM_API_HASH")
    telegram_bot_token: Optional[str] = Field(None, env="TELEGRAM_BOT_TOKEN")

    groq_api_key: Optional[str] = Field(None, env="GROQ_API_KEY")
    gemini_api_key: Optional[str] = Field(None, env="GEMINI_API_KEY")
    ollama_base_url: str = Field("http://localhost:11434", env="OLLAMA_BASE_URL")

    bhashini_user_id: Optional[str] = Field(None, env="BHASHINI_USER_ID")
    bhashini_api_key: Optional[str] = Field(None, env="BHASHINI_API_KEY")
    bhashini_pipeline_id: Optional[str] = Field(None, env="BHASHINI_PIPELINE_ID")

    worldmonitor_base: str = Field("https://worldmonitor.app", env="WORLDMONITOR_BASE")
    worldmonitor_tech: str = Field("https://tech.worldmonitor.app", env="WORLDMONITOR_TECH")
    worldmonitor_finance: str = Field("https://finance.worldmonitor.app", env="WORLDMONITOR_FINANCE")
    worldmonitor_happy: str = Field("https://happy.worldmonitor.app", env="WORLDMONITOR_HAPPY")

    @property
    def cors_origins_list(self) -> List[str]:
        return [o.strip() for o in self.cors_origins.split(",")]

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
