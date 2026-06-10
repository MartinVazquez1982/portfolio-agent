from agent.graph import build_agent_graph

question = "Who's Frida Kahlo?"  # Example question, can be replaced with any input

graph = build_agent_graph()
result = graph.invoke({"question": question})

print(f"Question   : {result['question']}")
print(f"Response:  : {result['response']}")