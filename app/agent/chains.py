from agent.llm import get_llm
from agent.prompts import validate_prompt
from agent.schemas import ValidationOutput

_llm = get_llm()

validate_chain = validate_prompt | _llm.with_structured_output(ValidationOutput)