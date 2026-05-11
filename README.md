# Interview Prep Agent

A LangGraph-powered agent that researches a company, analyses a job description against your CV, and runs an interactive mock interview — tracking your weak areas across sessions.

## Architecture

```
[Input: JD + Company]
        ↓
[Research Node]      ← Tavily web search (company culture, news, interview patterns)
        ↓
[Analyse Node]       ← Maps JD requirements against your CV
        ↓
[Generate Node]      ← Creates 6 tailored questions (behavioural / technical / FDE)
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

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env
# Fill in your API keys in .env
```

Get a free Tavily API key at https://tavily.com

## Usage

1. Drop your CV PDF into `data/cv.pdf`
2. Run:
```bash
python main.py
```
3. Enter the company name and paste the job description
4. Answer each question in the terminal
5. Review your session summary and weak areas

## Session Persistence

Each session is saved to `data/sessions/<company_name>.json`.
Re-run for the same company to track your improvement over time.

## Extending This Project

| Feature | How |
|---|---|
| Add a Gradio UI | Wrap `main.py` in a Gradio interface |
| Add MCP tool server | Expose `search_company` as an MCP tool |
| Multi-agent | Separate research agent + quiz agent communicating via state |
| Scoring dashboard | Read all session JSONs and plot score trends |
