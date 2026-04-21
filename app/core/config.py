from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    GITHUB_TOKEN: str
    GITHUB_WEBHOOK_SECRET: str
    OLLAMA_API_URL: str = "http://localhost:11434/api/generate"
    OLLAMA_MODEL: str = "llama3"

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()
