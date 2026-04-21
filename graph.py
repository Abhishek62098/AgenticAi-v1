from langgraph.graph import StateGraph, END
from state import State
from retrive import retrieve_documents
from generate import generate_answer
from router import router

def retrieve_node(state: State) -> State:
    """Node for retrieving documents"""
    question = state.get("question", "")
    context = retrieve_documents(question)
    state["context"] = context
    state["current_step"] = "retrieve"
    return state

def generate_node(state: State) -> State:
    """Node for generating answers"""
    question = state.get("question", "")
    context = state.get("context", "")
    answer = generate_answer(question, context)
    state["answer"] = answer
    state["current_step"] = "generate"
    return state

# Build the graph
workflow = StateGraph(State)

# Add nodes
workflow.add_node("retrieve", retrieve_node)
workflow.add_node("generate", generate_node)

# Set entry point
workflow.set_entry_point("retrieve")

# Add edges
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", END)

# Compile the graph
graph = workflow.compile()




