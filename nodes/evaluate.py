from llm import llm
from state import InterviewState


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
