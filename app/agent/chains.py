from app.config import settings
from app.agent.prompts import validate_prompt, search_prompt, generate_prompt

_llm = settings.get_llm()

validate_chain = validate_prompt | _llm
search_chain = search_prompt | _llm
generate_chain = generate_prompt | _llm
