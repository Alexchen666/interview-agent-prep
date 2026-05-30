from llm import llm
from state import InterviewState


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
