from pydantic_settings import BaseSettings
from typing import Literal

class Settings(BaseSettings):
    # LLM
    provider: Literal["openai", "anthropic"] = "anthropic"
    model: str = "claude-sonnet-4-20250514"
    temperature: float = 0
    
    # Agent
    max_questions_per_session: int = 5
    max_search_attempts: int = 2
    
    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()