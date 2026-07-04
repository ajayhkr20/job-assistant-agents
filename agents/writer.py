from langchain_google_genai import ChatGoogleGenerativeAI
from state import AgentState

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.4)
WRITER_PROMPT = """You are writing tailored resume bullet points.

Key Requirements from job:
{requirements}

ATS Keywords to include:
{keywords}

{feedback_section}

Write 4-5 resume bullet points that would fit a backend developer's resume,
naturally incorporating the ATS keywords. Use strong action verbs and quantify
impact where reasonable.
"""

def writer_node(state: AgentState) -> dict:
    feedback_section = ""
    if state.get("critique"):
        feedback_section = f"Previous critique to address:\n{state['critique']}\n"

    prompt = WRITER_PROMPT.format(
        resume=state["resume_text"],
        requirements=state["extracted_requirements"],
        keywords=state["ats_keywords"],
        feedback_section=feedback_section
        )
    response = llm.invoke(prompt)

    return {
        "draft_bullets": response.content,
        "revision_count": state.get("revision_count", 0) + 1
    }