from dotenv import load_dotenv

from graph import build_graph
from tools.cv import read_cv
from tools.session import save_session

load_dotenv()

CV_PATH = "data/cv.pdf"   # drop your CV here


def main():
    print("=" * 60)
    print("       🎯 Interview Prep Agent")
    print("=" * 60)

    company_name = input("\nCompany name (e.g. Mistral AI): ").strip()
    job_title = input("Job title (e.g. Forward Deployed Engineer): ").strip()
    print("\nPaste the job description below.")
    print("Press Enter twice on a blank line when done:\n")

    lines = []
    while True:
        line = input()
        if line == "" and lines and lines[-1] == "":
            break
        lines.append(line)
    job_description = "\n".join(lines).strip()

    print("\n📄 Reading your CV...")
    cv_content = read_cv(CV_PATH)

    # Build and run the graph
    app = build_graph()
    final_state = app.invoke({
        "job_description":       job_description,
        "company_name":          company_name,
        "job_title":             job_title,
        "cv_content":            cv_content,
        "company_research":      "",
        "jd_requirements":       [],
        "cv_highlights":         [],
        "questions":             [],
        "current_question_index": 0,
        "answers":               [],
        "weak_areas":            [],
        "session_summary":       "",
        "_current_answer":       None,
    })

    # Print final summary
    print("\n" + "=" * 60)
    print("SESSION SUMMARY")
    print("=" * 60)
    print(f"\n{final_state['session_summary']}")
    print("\n⚠️  Areas to work on:")
    for area in final_state["weak_areas"]:
        print(f"   • {area}")

    # Persist session
    save_session(company_name, final_state["weak_areas"], final_state["session_summary"])


if __name__ == "__main__":
    main()
