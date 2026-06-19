from langgraph.graph import StateGraph, END
from typing import TypedDict, Optional
from chains import run_quiz_chain, run_validation_chain
import json

# Definisi State — data yang mengalir antar node
class QuizState(TypedDict):
    topic: str
    num_questions: int
    difficulty: str
    quiz_data: Optional[dict]
    validation_result: Optional[dict]
    is_valid: bool
    error: Optional[str]
    retry_count: int

# ── NODE 1: Generate soal ──────────────────────────
def generate_quiz(state: QuizState) -> QuizState:
    print(f"[Node 1] Generating quiz tentang: {state['topic']}")
    try:
        result = run_quiz_chain(
            topic=state["topic"],
            num_questions=state["num_questions"],
            difficulty=state["difficulty"]
        )
        return {**state, "quiz_data": result, "error": None}
    except Exception as e:
        return {**state, "error": str(e)}

# ── NODE 2: Validasi soal ──────────────────────────
def validate_quiz(state: QuizState) -> QuizState:
    print("[Node 2] Validating quiz...")
    try:
        result = run_validation_chain(
            questions_json=json.dumps(state["quiz_data"], ensure_ascii=False)
        )
        return {
            **state,
            "validation_result": result,
            "is_valid": result.get("is_valid", False)
        }
    except Exception as e:
        return {**state, "error": str(e), "is_valid": False}

# ── NODE 3: Format output final ────────────────────
def format_output(state: QuizState) -> QuizState:
    print("[Node 3] Formatting output...")
    return {**state}

# ── CONDITIONAL EDGE: valid atau retry? ───────────
def check_validation(state: QuizState) -> str:
    if state.get("error"):
        return "error"
    if state["is_valid"]:
        return "valid"
    if state.get("retry_count", 0) >= 2:
        return "valid"  # paksa lanjut setelah 2x retry
    return "retry"

# ── Bangun Graph ───────────────────────────────────
def build_graph():
    graph = StateGraph(QuizState)

    # Tambah nodes
    graph.add_node("generate", generate_quiz)
    graph.add_node("validate", validate_quiz)
    graph.add_node("format", format_output)

    # Entry point
    graph.set_entry_point("generate")

    # Edge: generate → validate
    graph.add_edge("generate", "validate")

    # Conditional edge dari validate
    graph.add_conditional_edges(
        "validate",
        check_validation,
        {
            "valid": "format",
            "retry": "generate",
            "error": END
        }
    )

    graph.add_edge("format", END)

    return graph.compile()

quiz_graph = build_graph()