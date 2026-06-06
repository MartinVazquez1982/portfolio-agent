from app.agent.state import AgentState
from app.agent.chains import validate_chain, search_chain, generate_chain


def validate_question(state: AgentState) -> dict:
    result = validate_chain.invoke({"question": state["question"]})
    is_relevant = (
        "RELEVANT" in result.content.upper()
        and "IRRELEVANT" not in result.content.upper()
    )
    return {"validation_question": is_relevant}


def responde_invalid_input(state: AgentState) -> dict:
    return state


def retrieve_information(state: AgentState) -> dict:
    return state


def search_additional_information(state: AgentState) -> dict:
    retrieved_docs = "\n".join(state.get("retrieved_docs", []))
    result = search_chain.invoke({
        "question": state["question"],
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
        "question": state["question"],
        "retrieved_docs": retrieved_docs or "Sin información recuperada.",
        "search_results": state.get("search_results", "Sin información adicional."),
    })
    return {"response": result.content}


def update_memory(state: AgentState) -> dict:
    return state
