# Job Application Assistant

A multi-agent system built with **LangGraph** that tailors resume bullet points to a specific job description — while actively checking itself for fabricated experience.

This project was built as a hands-on introduction to agentic workflows: shared state across agents, and conditional edges that let one agent send work back to another.

## How it works

Three agents run in a graph, coordinated through a shared `AgentState`:

```
Analyzer → Writer → Critic ──┬── APPROVED → done
                              └── NEEDS_REVISION → back to Writer (max 3 loops)
```

- **Analyzer** — reads the job description and extracts the key requirements and ATS keywords an applicant tracking system would scan for.
- **Writer** — drafts 4–5 tailored resume bullet points using those requirements/keywords, incorporating any feedback from the Critic on revision passes.
- **Critic** — fact-checks the draft against the candidate's *actual* background first (rejecting any invented numbers or claims), then checks quality. It either approves the draft or sends specific feedback back to the Writer.

The loop is capped at 3 revisions as a safety valve against infinite cycles.

## Project structure

```
job-assistant-agents/
├── agents/
│   ├── analyzer.py      # extracts requirements + ATS keywords from the JD
│   ├── writer.py        # drafts resume bullets
│   └── critic.py        # fact-checks + quality-checks, routes the loop
├── state.py             # shared AgentState (TypedDict) passed between nodes
├── graph.py             # builds and wires the LangGraph StateGraph
├── main.py              # CLI entry point — runs the graph on a sample JD + resume.pdf
├── api.py               # FastAPI wrapper exposing /generate-bullets
├── ui.py                # Streamlit front-end that calls the API
├── requirements.txt
└── .env.example
```

## Setup

1. Clone the repo and create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Add your Gemini API key:
   ```bash
   cp .env.example .env
   # then edit .env and paste your GOOGLE_API_KEY
   ```

## Usage

**Option A — CLI (quickest way to see the graph run):**
```bash
python main.py
```
Uses a sample job description and reads `resume.pdf` from the project root.

**Option B — API + Streamlit UI:**
```bash
# terminal 1
uvicorn api:app --reload

# terminal 2
streamlit run ui.py
```
Paste a job description and your resume/background text into the UI to generate tailored bullets.

## Notes

- Models are set to `gemini-2.5-flash-lite` in each agent file (`analyzer.py`, `writer.py`, `critic.py`). Update these if Google deprecates or renames the model.
- `resume.pdf` is excluded from version control via `.gitignore` — it contains personal information. Add your own copy locally before running `main.py`.
