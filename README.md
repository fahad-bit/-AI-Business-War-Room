# 🚀 AI Business War Room — Investor-Grade Multi-Agent Analyzer

AI Business War room is a multi-agent system that analyzes startup ideas using specialized agents (Market, Finance, Risk, Marketing) and a CEO synthesis agent. The UI is a Streamlit dashboard that produces investor-grade, structured JSON reports and a human-readable executive summary.

This repository ships with a safe local LLM fallback so the app runs without an external API for quick demos. For production-quality analysis, provide a Groq API key in `.env`.

Key points:
- Agents run in parallel and return strict JSON objects.
- CEO detects contradictions and applies hard decision rules.
- Local fallback enables offline testing; add `GROQ_API_KEY` for real LLM results.

---

## Quick Start (Windows)

1. Create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Configure API key (optional — required for real LLM):

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_real_groq_api_key_here
```

If you don't provide an API key the app will use a safe local fallback in `utils/llm.py`.

3. Run the app:

```powershell
streamlit run app.py
```

Open the Local URL printed by Streamlit (usually http://localhost:8501+).

---

## Files of Interest

- `app.py` — Streamlit UI and dashboard
- `requirements.txt` — Python dependencies
- `agents/` — Agent implementations (`market.py`, `finance.py`, `risk.py`, `marketing.py`, `ceo.py`)
- `utils/llm.py` — Groq client wrapper with a local fallback (edited)
- `utils/models.py` — Dataclasses for structured outputs

---

## Notes for GitHub

- This README is concise and focused for GitHub discovery. Consider adding a `CONTRIBUTING.md` and `LICENSE` before publishing.
- If you want me to create a minimal `.github/workflows/ci.yml` to run linting/tests on push, I can add that.

---

**Status**: Updated for GitHub. Last updated: 2026-07-06
