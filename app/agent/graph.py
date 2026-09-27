from agent.state import AgentState
from agent.checkpointer import get_checkpointer
from langgraph.graph import StateGraph, START, END
from agent.nodes import (
    validate_question,
    tool_loop,
    invalid_input,
)

def build_agent_graph() -> StateGraph[AgentState]:
    graph = StateGraph(AgentState)
    
    # Nodes
    graph.add_node("validate_question", validate_question)
    graph.add_node("tool_loop", tool_loop)
    graph.add_node("invalid_input", invalid_input)

    # Edges
    graph.add_edge(START, "validate_question")
    graph.add_conditional_edges(
        "validate_question",
        lambda state: "tool_loop" if state.get("validation_result") else "invalid_input"
    )
    graph.add_edge("tool_loop", END)
    graph.add_edge("invalid_input", END)
    
    return graph.compile(checkpointer=get_checkpointer())