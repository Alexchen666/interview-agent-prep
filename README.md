# Interview Prep Agent

A LangGraph-powered agent that researches a company, analyses a job description against your CV, and runs an interactive mock interview — tracking your weak areas across sessions.

## Architecture

```
[Input: JD + Company + Job Title]
        ↓
[Research Node]      ← Tavily web search (company culture, news, interview patterns)
        ↓
[Analyse Node]       ← Maps JD requirements against your CV
        ↓
[Generate Node]      ← Creates 6 tailored questions (behavioural / technical / role-specific)
        ↓
[Quiz Loop] ←──────────────────┐
        ↓                      │
[Evaluate Node]                │ repeat until all questions done
        ↓                      │
  more questions? ─── Yes ─────┘
        │ No
        ↓
[Summarise Node]     ← Identifies weak areas, saves session to disk
```

## Project Structure

```
main.py          ← CLI entrypoint
graph.py         ← LangGraph wiring
state.py         ← InterviewState TypedDict
llm.py           ← shared Anthropic LLM client
nodes/
  research.py    ← company web research
  analyse.py     ← JD vs CV analysis
  questions.py   ← question generation
  quiz.py        ← interactive Q&A
  evaluate.py    ← answer scoring and feedback
  summary.py     ← session summary
tools/
  cv.py          ← PDF text extraction
  search.py      ← Tavily company search
  session.py     ← session persistence
data/            ← CV PDF and saved sessions (gitignored)
```

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
cp .env.example .env
# Fill in your API keys in .env
```

API keys needed:
- `ANTHROPIC_API_KEY` — [console.anthropic.com](https://console.anthropic.com)
- `TAVILY_API_KEY` — [tavily.com](https://tavily.com) (free tier available)

## Usage

1. Drop your CV PDF into `data/cv.pdf`
2. Run:
```bash
uv run python main.py
```
3. Enter the company name, job title, and paste the job description
4. Answer each question in the terminal (press Enter twice on a blank line to submit)
5. Review your session summary and weak areas

## Session Persistence

Each session is saved to `data/<company_name>.json`. Re-run for the same company to build up a history and track improvement over time.

## Extending This Project

| Feature | How |
|---|---|
| Add a Gradio UI | Wrap `main.py` in a Gradio interface |
| Add MCP tool server | Expose `search_company` as an MCP tool |
| Multi-agent | Separate research agent + quiz agent communicating via state |
| Scoring dashboard | Read all session JSONs and plot score trends |
