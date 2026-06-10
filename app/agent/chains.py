from config import settings
from agent.prompts import validate_prompt, search_prompt, generate_prompt
from agent.schemas import ValidationOutput

_llm = settings.get_llm()

validate_chain = validate_prompt | _llm.with_structured_output(ValidationOutput)
search_chain = search_prompt | _llm
generate_chain = generate_prompt | _llm
