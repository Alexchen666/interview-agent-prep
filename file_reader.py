import json
from pathlib import Path

from pypdf import PdfReader

SESSIONS_DIR = Path(__file__).parent.parent / "data" / "sessions"


def read_cv(pdf_path: str) -> str:
    """Extract text content from CV PDF."""
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text.strip()


def save_session(company_name: str, weak_areas: list, summary: str) -> None:
    """Persist session results for tracking progress over time."""
    SESSIONS_DIR.mkdir(exist_ok=True)
    session_file = (
        SESSIONS_DIR / f"{company_name.lower().replace(' ', '_')}.json"
    )

    # Load existing sessions if any
    history = []
    if session_file.exists():
        with open(session_file) as f:
            history = json.load(f)

    history.append(
        {
            "timestamp": __import__("datetime").datetime.now().isoformat(),
            "weak_areas": weak_areas,
            "summary": summary,
        }
    )

    with open(session_file, "w") as f:
        json.dump(history, f, indent=2)
    print(f"\n✅ Session saved to {session_file}")


def load_session_history(company_name: str) -> list:
    """Load past sessions for a company to track improvement."""
    session_file = (
        SESSIONS_DIR / f"{company_name.lower().replace(' ', '_')}.json"
    )
    if not session_file.exists():
        return []
    with open(session_file) as f:
        return json.load(f)
