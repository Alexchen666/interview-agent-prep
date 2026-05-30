from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

from state import InterviewState
from tools.web_search import search_company

load_dotenv()

llm = ChatAnthropic(model="claude-opus-4-8")


# ── Node 1: Research ──────────────────────────────────────────────────────────


def research_node(state: InterviewState) -> dict:
    print(f"\n🔍 Researching {state['company_name']}...")
    research = search_company(state["company_name"])
    return {"company_research": research}


# ── Node 2: Analyse JD vs CV ──────────────────────────────────────────────────


def analyse_node(state: InterviewState) -> dict:
    print("\n📋 Analysing job description against your CV...")
    prompt = f"""
You are helping a candidate prepare for an interview.

JOB DESCRIPTION:
{state["job_description"]}

CANDIDATE CV:
{state["cv_content"]}

COMPANY RESEARCH:
{state["company_research"]}

Extract:
1. The 5 most important requirements from the JD (as a list)
2. The 5 strongest CV highlights that match this role (as a list)

Respond in this exact format:
REQUIREMENTS:
- ...

CV_HIGHLIGHTS:
- ...
"""
    response = llm.invoke(prompt).content
    lines = response.split("\n")

    requirements, highlights = [], []
    current = None
    for line in lines:
        if "REQUIREMENTS:" in line:
            current = "req"
        elif "CV_HIGHLIGHTS:" in line:
            current = "cv"
        elif line.strip().startswith("-") and current == "req":
            requirements.append(line.strip()[1:].strip())
        elif line.strip().startswith("-") and current == "cv":
            highlights.append(line.strip()[1:].strip())

    return {"jd_requirements": requirements, "cv_highlights": highlights}


# ── Node 3: Generate Questions ────────────────────────────────────────────────


def generate_questions_node(state: InterviewState) -> dict:
    print("\n❓ Generating interview questions...")
    prompt = f"""
Generate 6 interview questions for a {state["job_title"]} role at {state["company_name"]}.

JOB DESCRIPTION:
{state["job_description"]}

JD Requirements: {state["jd_requirements"]}
Candidate Highlights: {state["cv_highlights"]}

Mix of:
- 2 behavioural questions (past experience)
- 2 technical questions (relevant to the role)
- 2 role-specific questions (scenarios for a {state["job_title"]})

For each question respond in this exact format:
TYPE: behavioural|technical|role_specific
TOPIC: <short topic label>
QUESTION: <the question>
---
"""
    response = llm.invoke(prompt).content
    blocks = response.split("---")
    questions = []
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        q = {}
        for line in block.split("\n"):
            if line.startswith("TYPE:"):
                q["type"] = line.replace("TYPE:", "").strip()
            elif line.startswith("TOPIC:"):
                q["topic"] = line.replace("TOPIC:", "").strip()
            elif line.startswith("QUESTION:"):
                q["question"] = line.replace("QUESTION:", "").strip()
        if len(q) == 3:
            questions.append(q)

    return {"questions": questions, "current_question_index": 0, "answers": []}


# ── Node 4: Quiz (Human-in-the-loop) ─────────────────────────────────────────


def quiz_node(state: InterviewState) -> dict:
    idx = state["current_question_index"]
    q = state["questions"][idx]

    print(f"\n{'=' * 60}")
    print(
        f"Question {idx + 1} of {len(state['questions'])} [{q['type'].upper()}]"
    )
    print(f"Topic: {q['topic']}")
    print(f"\n{q['question']}\n")
    print("Your answer (press Enter twice when done):")

    lines = []
    while True:
        line = input()
        if line == "" and lines and lines[-1] == "":
            break
        lines.append(line)
    user_answer = "\n".join(lines).strip()

    return {"_current_answer": user_answer}  # temp field for evaluate_node


# ── Node 5: Evaluate Answer ───────────────────────────────────────────────────


def evaluate_node(state: InterviewState) -> dict:
    idx = state["current_question_index"]
    q = state["questions"][idx]
    user_answer = state.get("_current_answer", "")

    prompt = f"""
You are an expert interviewer evaluating a candidate's answer.

QUESTION: {q["question"]}
TYPE: {q["type"]}

CANDIDATE ANSWER:
{user_answer}

Score the answer from 1–5 and give brief feedback.
Respond in this exact format:
SCORE: <1-5>
STRONG: <one strong point>
WEAK: <one weak point>
FEEDBACK: <2-3 sentences of constructive feedback>
"""
    response = llm.invoke(prompt).content
    score, strong, weak, feedback = 3, "", "", ""
    for line in response.split("\n"):
        if line.startswith("SCORE:"):
            try:
                score = int(line.replace("SCORE:", "").strip())
            except ValueError:
                pass
        elif line.startswith("STRONG:"):
            strong = line.replace("STRONG:", "").strip()
        elif line.startswith("WEAK:"):
            weak = line.replace("WEAK:", "").strip()
        elif line.startswith("FEEDBACK:"):
            feedback = line.replace("FEEDBACK:", "").strip()

    print(f"\n📊 Score: {score}/5")
    print(f"✅ Strong: {strong}")
    print(f"⚠️  Weak: {weak}")
    print(f"💬 {feedback}")

    answer_record = {
        "question": q["question"],
        "user_answer": user_answer,
        "score": score,
        "feedback": feedback,
        "strong_points": [strong],
        "weak_points": [weak],
    }

    updated_answers = state.get("answers", []) + [answer_record]
    return {
        "answers": updated_answers,
        "current_question_index": idx + 1,
        "_current_answer": None,
    }


# ── Node 6: Session Summary ───────────────────────────────────────────────────


def summarise_node(state: InterviewState) -> dict:
    print("\n📝 Generating session summary...")
    answers_text = "\n".join(
        [
            f"Q: {a['question']}\nScore: {a['score']}/5\nWeak: {a['weak_points']}"
            for a in state["answers"]
        ]
    )
    prompt = f"""
Based on this interview practice session, identify the top 3 weak areas and write a short summary.

{answers_text}

Respond in this exact format:
WEAK_AREAS:
- ...
- ...
- ...

SUMMARY:
<3-4 sentences>
"""
    response = llm.invoke(prompt).content
    weak_areas, summary = [], ""
    current = None
    for line in response.split("\n"):
        if "WEAK_AREAS:" in line:
            current = "weak"
        elif "SUMMARY:" in line:
            current = "summary"
        elif line.strip().startswith("-") and current == "weak":
            weak_areas.append(line.strip()[1:].strip())
        elif current == "summary" and line.strip():
            summary += line.strip() + " "

    return {"weak_areas": weak_areas, "session_summary": summary.strip()}
