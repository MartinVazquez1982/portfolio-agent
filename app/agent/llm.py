from config import settings
from functools import lru_cache
from langchain.chat_models import init_chat_model

@lru_cache
def get_llm():
    return init_chat_model(
        model=f"{settings.provider}:{settings.model}",
        temperature=settings.temperature,
    )