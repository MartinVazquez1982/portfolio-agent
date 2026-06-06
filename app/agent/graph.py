from app.agent.state import AgentState
from langgraph.graph import StateGraph, START, END  
from app.agent.nodes import (
    validate_question,
    retrieve_information,
    responde_invalid_input,
    decide_search_more_information,
    search_additional_information,
    generate_response,
    update_memory,
)

def build_agent_graph() -> StateGraph[AgentState]:
    graph = StateGraph(AgentState)

    # Nodes
    graph.add_node("validate_question", validate_question)
    graph.add_node("retrieve", retrieve_information)
    graph.add_node("decide_search_more_information", decide_search_more_information)
    graph.add_node("search", search_additional_information)
    graph.add_node("generate", generate_response)
    graph.add_node("update_memory", update_memory)
    graph.add_node("respond_invalid_input", responde_invalid_input)

    # Edges
    graph.add_edge(START, "validate_question")
    graph.add_conditional_edges(
        "validate_question", 
        lambda state: "respond_invalid_input" if not state.get("validation_question") else "retrieve"
    )
    graph.add_edge("respond_invalid_input", "update_memory")
    graph.add_edge("retrieve", "decide_search_more_information")
    graph.add_conditional_edges(
        "decide_search_more_information", 
        lambda state: "search" if state.get("need_more_info") else "generate"
    )
    graph.add_edge("search", "generate")
    graph.add_edge("generate", "update_memory")
    graph.add_edge("update_memory", END)
    
    return graph.compile()