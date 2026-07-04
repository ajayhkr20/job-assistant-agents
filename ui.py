import streamlit as st
import requests

st.set_page_config(page_title="Job Application Assistant", page_icon="📝")

st.title("📝 Job Application Assistant")
st.caption("Multi-agent system: Analyzer → Writer → Critic (LangGraph)")

API_URL = "http://127.0.0.1:8000/generate-bullets"

col1, col2 = st.columns(2)

with col1:
    job_description = st.text_area(
        "Job Description",
        height=250,
        placeholder="Paste the job posting here..."
    )

with col2:
    resume_text = st.text_area(
        "Your Resume / Background",
        height=250,
        placeholder="Paste your resume text or experience here..."
    )

if st.button("Generate Tailored Bullets", type="primary"):
    if not job_description or not resume_text:
        st.warning("Please fill in both fields.")
    else:
        with st.spinner("Agents working... (Analyzer → Writer → Critic)"):
            try:
                response = requests.post(
                    API_URL,
                    json={
                        "job_description": job_description,
                        "resume_text": resume_text
                    },
                    timeout=60
                )
                response.raise_for_status()
                data = response.json()

                st.success(f"Done — {data['revisions_needed']} revision(s) needed")

                st.subheader("Tailored Resume Bullets")
                st.markdown(data["final_bullets"])

                with st.expander("See extracted requirements & keywords"):
                    st.write("**Requirements:**", data["extracted_requirements"])
                    st.write("**ATS Keywords:**", data["ats_keywords"])

            except requests.exceptions.ConnectionError:
                st.error("Can't reach the API. Is `uvicorn api:app --reload` running?")
            except Exception as e:
                st.error(f"Something went wrong: {e}")