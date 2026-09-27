from functools import lru_cache

@lru_cache
def get_checkpointer():
    from langgraph.checkpoint.memory import MemorySaver
    return MemorySaver()