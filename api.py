from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
load_dotenv()

from graph import build_graph

app = FastAPI(title="Job Application Assistant")
graph_app = build_graph()  # compile once at startup, reuse across requests

class JobRequest(BaseModel):
    job_description: str
    resume_text: str

class JobResponse(BaseModel):
    final_bullets: str
    revisions_needed: int
    extracted_requirements: str
    ats_keywords: str

@app.post("/generate-bullets", response_model=JobResponse)
def generate_bullets(payload: JobRequest):
    result = graph_app.invoke({
        "job_description": payload.job_description,
        "resume_text": payload.resume_text,
        "revision_count": 0
    })

    return JobResponse(
        final_bullets=result.get("final_output", result.get("draft_bullets")),
        revisions_needed=result["revision_count"],
        extracted_requirements=result["extracted_requirements"],
        ats_keywords=result["ats_keywords"]
    )