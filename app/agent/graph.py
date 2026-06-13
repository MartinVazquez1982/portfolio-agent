from agent.state import AgentState
from config import settings
from langgraph.graph import StateGraph, START, END
from agent.nodes import (
    validate_question,
    rewrite_question,
    retrieve_information,
    invalid_input,
    decide_search_more_information,
    search_additional_information,
    generate_response,
    update_memory,
)

def build_agent_graph() -> StateGraph[AgentState]:
    graph = StateGraph(AgentState)
    
    # Nodes
    graph.add_node("validate_question", validate_question)
    graph.add_node("rewrite_question", rewrite_question)
    graph.add_node("retrieve", retrieve_information)
    graph.add_node("invalid_input", invalid_input)

    # Edges
    graph.add_edge(START, "validate_question")
    graph.add_conditional_edges(
        "validate_question",
        lambda state: "rewrite_question" if state.get("validation_result") else "invalid_input"
    )
    graph.add_edge("rewrite_question", "retrieve")
    graph.add_edge("retrieve", END)
    graph.add_edge("invalid_input", END)

    '''
    # Nodes
    graph.add_node("validate_question", validate_question)
    graph.add_node("retrieve", retrieve_information)
    graph.add_node("decide_search_more_information", decide_search_more_information)
    graph.add_node("search", search_additional_information)
    graph.add_node("generate", generate_response)
    graph.add_node("update_memory", update_memory)
    graph.add_node("invalid_input", invalid_input)

    # Edges
    graph.add_edge(START, "validate_question")
    graph.add_conditional_edges(
        "validate_question", 
        lambda state: "invalid_input" if not state.get("validation_result") else "retrieve"
    )
    graph.add_edge("invalid_input", "update_memory")
    graph.add_edge("retrieve", "decide_search_more_information")
    graph.add_conditional_edges(
        "decide_search_more_information", 
        lambda state: "search" if state.get("need_more_info") else "generate"
    )
    graph.add_edge("search", "generate")
    graph.add_edge("generate", "update_memory")
    graph.add_edge("update_memory", END)
    '''
    
    return graph.compile(checkpointer=settings.get_checkpointer())