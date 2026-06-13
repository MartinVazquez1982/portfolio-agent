from config import settings
from agent.prompts import validate_prompt, rewrite_prompt, search_prompt, generate_prompt
from agent.schemas import ValidationOutput
from langchain_core.output_parsers import StrOutputParser

_llm = settings.get_llm()

validate_chain = validate_prompt | _llm.with_structured_output(ValidationOutput)
rewrite_chain = rewrite_prompt | _llm | StrOutputParser()
search_chain = search_prompt | _llm
generate_chain = generate_prompt | _llm
