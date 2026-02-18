from typing import TypedDict
from langgraph.graph import StateGraph, END
from summarize import summarize_image
from memory import add_event

class State(TypedDict):
    image: object
    summary: str

def summarize_node(state):
    summary = summarize_image(state["image"])
    return {"summary": summary}

def memory_node(state):
    add_event(state["summary"])
    return state

def build_graph():
    builder = StateGraph(State)

    builder.add_node("summarize", summarize_node)
    builder.add_node("memory", memory_node)

    builder.set_entry_point("summarize")
    builder.add_edge("summarize", "memory")
    builder.add_edge("memory", END)

    return builder.compile()

graph = build_graph()

def run_pipeline(image):
    graph.invoke({"image": image})