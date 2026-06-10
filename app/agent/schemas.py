from typing import Literal
from pydantic import BaseModel


class ValidationOutput(BaseModel):
    is_relevant: bool
    reason: str
    language: Literal["es", "en"]
