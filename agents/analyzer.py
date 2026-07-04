import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from state import AgentState

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)

ANALYZER_PROMPT = """You are analyzing a job description to extract what matters for a resume.

Job Description:
{jd}

Return two things clearly labeled:
1. KEY REQUIREMENTS: the 5-7 most important technical/experience requirements
2. ATS KEYWORDS: exact terms an ATS would scan for tools, frameworks, certifications
"""

def analyzer_node(state: AgentState) -> dict:
    prompt = ANALYZER_PROMPT.format(jd=state["job_description"])
    response = llm.invoke(prompt)

    text = response.content

    requirements = text.split("ATS KEYWORDS:")[0].replace("KEY REQUIREMENTS:", "").strip()
    keywords = text.split("ATS KEYWORDS:")[1].strip() if "ATS KEYWORDS:" in text else ""

    return {
        "extracted_requirements": requirements,
        "ats_keywords": keywords
    }