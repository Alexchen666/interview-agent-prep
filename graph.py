from langgraph.graph import END, StateGraph

from nodes import (
    analyse_node,
    evaluate_node,
    generate_questions_node,
    quiz_node,
    research_node,
    summarise_node,
)
from state import InterviewState


def should_continue_quiz(state: InterviewState) -> str:
    """Conditional edge: keep quizzing or move to summary."""
    if state["current_question_index"] >= len(state["questions"]):
        return "summarise"
    return "quiz"


def build_graph() -> StateGraph:
    graph = StateGraph(InterviewState)

    # Add nodes
    graph.add_node("research", research_node)
    graph.add_node("analyse", analyse_node)
    graph.add_node("generate", generate_questions_node)
    graph.add_node("quiz", quiz_node)
    graph.add_node("evaluate", evaluate_node)
    graph.add_node("summarise", summarise_node)

    # Linear flow up to the quiz loop
    graph.set_entry_point("research")
    graph.add_edge("research", "analyse")
    graph.add_edge("analyse", "generate")
    graph.add_edge("generate", "quiz")

    # Quiz → Evaluate → conditional branch
    graph.add_edge("quiz", "evaluate")
    graph.add_conditional_edges(
        "evaluate",
        should_continue_quiz,
        {
            "quiz": "quiz",  # more questions remain
            "summarise": "summarise",  # all done
        },
    )

    graph.add_edge("summarise", END)

    return graph.compile()
