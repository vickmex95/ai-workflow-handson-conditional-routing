"""
A simple example of using LangGraph to create a friendly greeting for a user.
"""

from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    message: str


def hello_node(state: State) -> State:
    return {"message": "Hello, World!"}


# Create the graph builder
graph_builder = StateGraph(State)

# Add the node to the graph
graph_builder.add_node(
    "hello", hello_node
)

# Add edges: START -> hello -> END
graph_builder.add_edge(START, "hello")
graph_builder.add_edge("hello", END)

app = graph_builder.compile()

# Invoke the app with an initial empty state
result = app.invoke({"message": ""})

print(result["message"])
