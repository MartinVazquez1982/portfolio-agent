from agent.graph import build_agent_graph
from langchain_core.messages import HumanMessage

question = "Who's Frida Kahlo?"  # Example question, can be replaced with any input
config = {"configurable": {"thread_id": "11234"}}
graph = build_agent_graph()
result = graph.invoke(
    {"messages": [HumanMessage(question)]},
    config=config
)

print(f"Question   : {result['messages'][-1].content}")
print(f"Response:  : {result['response']}")