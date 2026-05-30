from pypdf import PdfReader


def read_cv(pdf_path: str) -> str:
    """Extract text content from CV PDF."""
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += (page.extract_text() or "") + "\n"
    return text.strip()
