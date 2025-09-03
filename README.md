# LangGraph + Gemini Action Agent (Emails, Weather, Reports, PDF, Files)

This single-file scaffold gives you a **working, extensible agent** built with:

- **Gemini** (google-genai) for reasoning + tool calling
- **LangGraph** for deterministic control flow
- **Gmail API** for reading/sending emails
- **Open‑Meteo APIs** for weather + geocoding + elevation
- **ReportLab** to export PDF
- Local filesystem writes (safeguarded to a sandbox dir)

## ▶️ Quickstart

1. Python 3.10+
2. `pip install -r requirements.txt` (see `REQUIREMENTS` string below for copy/paste)
3. Put a **Gemini API key** in `.env` as `GEMINI_API_KEY=...`
4. Enable Gmail API for your Google project, download OAuth **client_secret.json** and place it next to this file.
5. First run will open a browser for consent (token cached in `token.json`).
6. Run: `python agent.py` then chat in the console.

## Security & Notes

- Email sending **asks for confirmation** unless the user explicitly says e.g. “send it now”.
- Files are saved under `./storage` only (prevents path traversal).
- Replace or extend tools as you need.

## REQUIREMENTS (copy to requirements.txt)

langgraph>=0.2.40
langchain>=0.2.16
langchain-google-genai>=2.0.5
google-genai>=1.4.0
google-api-python-client>=2.147.0
google-auth>=2.35.0
google-auth-oauthlib>=1.2.1
python-dotenv>=1.0.1
requests>=2.32.3
pydantic>=2.8.2
reportlab>=4.2.2

## .env example

GEMINI_API_KEY=YOUR_KEY_HERE

# Commands

```bash
uv run fastmcp run fastmymcp.py:mcp --transport http --port 8000
```
