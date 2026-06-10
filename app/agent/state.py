from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage
import operator


class AgentState(TypedDict):
    question: str
    validation_result: bool
    validation_reason: str
    language: str
    retrieved_docs: list[str]
    need_more_info: bool
    search_attempts: int
    search_results: str
    response: str
    messages: Annotated[Sequence[BaseMessage], operator.add]
