from langchain_google_genai import ChatGoogleGenerativeAI
from state import AgentState

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)

CRITIC_PROMPT = """You are a strict fact-checker reviewing resume bullet points
for FABRICATION, not just quality.

Candidate's ACTUAL background (the only source of truth):
{resume}

Draft Bullets:
{bullets}

Requirements: {requirements}
ATS Keywords: {keywords}

STEP 1 — Fact-check: For EVERY number, percentage, or metric in the draft bullets,
check if it appears in the candidate's actual background above. If ANY number
appears in the bullets that is NOT traceable to the actual background, this is
FABRICATION and must be rejected.

STEP 2 — Quality check: Only if Step 1 passes, check that keywords are naturally
incorporated and bullets are strong.

If both checks pass, respond with exactly: APPROVED

Otherwise, respond with: NEEDS_REVISION followed by a newline, then list:
- Any fabricated metrics (quote the exact fabricated number)
- Any quality issues
"""

def critic_node(state: AgentState) -> dict:
    prompt = CRITIC_PROMPT.format(
        resume=state["resume_text"],
        requirements=state["extracted_requirements"],
        keywords=state["ats_keywords"],
        bullets=state["draft_bullets"]
    )
    response = llm.invoke(prompt).content

    if response.strip().startswith("APPROVED"):
        return {"critique": None, "final_output": state["draft_bullets"]}
    else:
        return {"critique": response}

def route_after_critic(state: AgentState) -> str:
    """This is the conditional edge function — it decides where the graph goes next."""
    if state.get("final_output"):
        return "end"
    if state.get("revision_count", 0) >= 3:
        # safety valve: don't loop forever
        return "end"
    return "revise"