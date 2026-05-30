from state import InterviewState


def quiz_node(state: InterviewState) -> dict:
    idx = state["current_question_index"]
    q = state["questions"][idx]

    print(f"\n{'=' * 60}")
    print(f"Question {idx + 1} of {len(state['questions'])} [{q['type'].upper()}]")
    print(f"Topic: {q['topic']}")
    print(f"\n{q['question']}\n")
    print("Your answer (press Enter twice when done):")

    lines = []
    prev_empty = False
    while True:
        line = input()
        if line == "":
            if prev_empty:
                break
            prev_empty = True
        else:
            prev_empty = False
        lines.append(line)
    user_answer = "\n".join(lines).strip()
    print("\n⏳ Answer received, evaluating...")

    return {"_current_answer": user_answer}
