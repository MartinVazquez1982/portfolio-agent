from agent.state import AgentState
from agent.chains import validate_chain, rewrite_chain, search_chain, generate_chain
from langchain_core.messages import AIMessage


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


def rewrite_question(state: AgentState) -> dict:
    result = rewrite_chain.invoke({"messages": state["messages"]})
    return {"rewritten_question": result}


def retrieve_information(state: AgentState) -> dict:
    return {}


def search_additional_information(state: AgentState) -> dict:
    retrieved_docs = "\n".join(state.get("retrieved_docs", []))
    result = search_chain.invoke({
        "question": state["messages"][-1].content,
        "retrieved_docs": retrieved_docs or "Sin contexto previo.",
    })
    return {
        "search_results": result.content,
        "search_attempts": state.get("search_attempts", 0) + 1,
    }


def decide_search_more_information(state: AgentState) -> dict:
    return state


def generate_response(state: AgentState) -> dict:
    retrieved_docs = "\n".join(state.get("retrieved_docs", []))
    result = generate_chain.invoke({
        "question": state["messages"][-1].content,
        "retrieved_docs": retrieved_docs or "Sin información recuperada.",
        "search_results": state.get("search_results", "Sin información adicional."),
    })
    return {"response": result.content}


def update_memory(state: AgentState) -> dict:
    return state
