from llm import llm
from state import InterviewState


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
