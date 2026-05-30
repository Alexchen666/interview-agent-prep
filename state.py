from typing import List, TypedDict


class Question(TypedDict):
    question: str
    type: str       # "behavioural" | "technical" | "role_specific"
    topic: str      # e.g. "LLM experience", "client communication"


class Answer(TypedDict):
    question: str
    user_answer: str
    score: int          # 1–5
    feedback: str
    strong_points: List[str]
    weak_points: List[str]


class InterviewState(TypedDict):
    # --- Input ---
    job_description: str
    company_name: str
    job_title: str
    cv_content: str

    # --- Research ---
    company_research: str           # scraped summary from web

    # --- Analysis ---
    jd_requirements: List[str]      # key requirements extracted from JD
    cv_highlights: List[str]        # relevant CV points mapped to JD

    # --- Questions ---
    questions: List[Question]
    current_question_index: int

    # --- Quiz ---
    answers: List[Answer]

    # --- Session Output ---
    weak_areas: List[str]
    session_summary: str

    # --- Internal (ephemeral per quiz turn) ---
    _current_answer: str | None
