from llm import llm
from state import InterviewState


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
