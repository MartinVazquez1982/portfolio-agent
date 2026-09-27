from dotenv import load_dotenv
load_dotenv()

from agent.graph import build_agent_graph
from langchain_core.messages import HumanMessage

question = "¿Donde trabaja Martin?"  # Example question, can be replaced with any input
config = {"configurable": {"thread_id": "11234"}}
graph = build_agent_graph()
result = graph.invoke(
    {"messages": [HumanMessage(question)]},
    config=config
)

print(result)
print(f"Question   : {result['messages'][-2].content}")
print(f"Response   : {result['messages'][-1].content}")