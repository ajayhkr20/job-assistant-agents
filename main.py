from dotenv import load_dotenv
load_dotenv()

from graph import build_graph
from pypdf import PdfReader

def load_resume(path: str) -> str:
    reader = PdfReader(path)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text

if __name__ == "__main__":
    app = build_graph()

    sample_jd = """
    We are looking for a Python Backend Developer with 2+ years experience
    in Django REST Framework, PostgreSQL, and Celery. Experience with Docker
    and AWS is a plus. Must be comfortable with REST API design and unit testing.
    """

    resume = load_resume("resume.pdf")

    result = app.invoke({
        "job_description": sample_jd,
        "resume_text": resume,
        "revision_count": 0
    })

    print("\nFINAL BULLETS:\n", result.get("final_output", result.get("draft_bullets")))
    print("\nRevisions needed:", result["revision_count"])