from pydantic_settings import BaseSettings
from typing import Literal

class Settings(BaseSettings):
    # LLM
    llm_provider: Literal["openai", "anthropic"] = "anthropic"
 
    # OpenAI
    openai_api_key: str
    openai_model: str = "gpt-4o-mini"
 
    # Anthropic
    anthropic_api_key: str
    anthropic_model: str = "claude-sonnet-4-20250514"
 
    temperature: float = 0
    
    # Embeddings
    embedding_provider: Literal["openai"] = "openai"
    embedding_model: str = "text-embedding-3-small"
    
    # Agent
    max_questions_per_session: int = 5
    max_search_attempts: int = 2
    
    # Knowledge Base
    kb_path: str = "app/knowledge_base/data/martin.md"
    chunk_size: int = 500
    chunk_overlap: int = 50
    
    class Config:
        env_file = ".env"
        
    def get_llm(self):
        if self.llm_provider == "openai":
            from langchain_openai import ChatOpenAI
            return ChatOpenAI(
                model=self.openai_model,
                temperature=self.temperature,
                api_key=self.openai_api_key,
            )
        elif self.llm_provider == "anthropic":
            from langchain_anthropic import ChatAnthropic
            return ChatAnthropic(
                model=self.anthropic_model,
                temperature=self.temperature,
                api_key=self.anthropic_api_key,
            )
        else:
            raise ValueError(f"Proveedor no soportado: {self.llm_provider}")
        
    def get_embedder(self):
        if self.embedding_provider == "openai":
            from langchain_openai import OpenAIEmbeddings
            return OpenAIEmbeddings(
                model=self.embedding_model,
                api_key=self.openai_api_key,
            )
        else:
            raise ValueError(f"Proveedor de embeddings no soportado: {self.embedding_provider}")
        
    def get_checkpointer(self):
        from langgraph.checkpoint.memory import MemorySaver
        return MemorySaver()

settings = Settings()