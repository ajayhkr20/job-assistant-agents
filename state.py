from typing import TypedDict, Optional

class AgentState(TypedDict):
    job_description: str
    resume_text: str
    extracted_requirements: Optional[str]
    ats_keywords: Optional[str]
    draft_bullets: Optional[str]
    critique: Optional[str]
    revision_count: int
    final_output: Optional[str]