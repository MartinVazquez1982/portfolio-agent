from agent.state import AgentState
from agent.llm import get_llm
from agent.tools import get_tools
from agent.chains import validate_chain
from agent.prompts import agent_prompt
from langchain_core.messages import AIMessage
from langchain.agents import create_agent


def validate_question(state: AgentState) -> dict:
    result = validate_chain.invoke({"messages": state["messages"]})
    return {
        "validation_result": result.is_relevant,
        "validation_reason": result.reason,
        "language": result.language,
    }

_INVALID_RESPONSES = {
    "en": "I'm sorry, I can only answer questions related to Martin Vazquez Arispe's professional background. Please ask me about his work experience, skills, education, or projects.",
    "es": "Lo siento, solo puedo responder preguntas relacionadas con el perfil profesional de Martin Vazquez Arispe. Por favor preguntame sobre su experiencia laboral, habilidades, educación o proyectos.",
}

def invalid_input(state: AgentState) -> dict:
    language = state.get("language", "en")
    return {"messages": [AIMessage(content=_INVALID_RESPONSES.get(language))]}


tool_loop = create_agent(
    model=get_llm(),
    tools=get_tools(),
    system_prompt=agent_prompt,
    name="tool_loop",
)