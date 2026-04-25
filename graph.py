from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph, END
from state import GraphState
from agents import (
    syllabus_agent,
    notes_agent,
    slides_agent,
    quiz_agent,
    lab_agent,
    reviewer_agent,
    chat_agent
)

def router(state: GraphState):
    if state.get("messages") and len(state.get("messages", [])) > 0:
        return "chat"
    return "syllabus"

# Create a global memory instance to be shared across the application session
shared_memory = MemorySaver()

def create_workflow():
    workflow = StateGraph(GraphState)

    # Add nodes
    workflow.add_node("syllabus", syllabus_agent)
    workflow.add_node("notes", notes_agent)
    workflow.add_node("slides", slides_agent)
    workflow.add_node("quizzes", quiz_agent)
    workflow.add_node("labs", lab_agent)
    workflow.add_node("reviewer", reviewer_agent)
    workflow.add_node("chat", chat_agent)

    # Add edges with conditional routing
    workflow.set_conditional_entry_point(
        router,
        {
            "syllabus": "syllabus",
            "chat": "chat"
        }
    )
    
    workflow.add_edge("syllabus", "notes")
    workflow.add_edge("notes", "slides")
    workflow.add_edge("slides", "quizzes")
    workflow.add_edge("quizzes", "labs")
    workflow.add_edge("labs", "reviewer")
    workflow.add_edge("reviewer", END)
    workflow.add_edge("chat", END)

    # Use the shared memory checkpointer
    return workflow.compile(checkpointer=shared_memory)
