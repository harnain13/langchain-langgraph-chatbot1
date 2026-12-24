# Chatbot1 — Session Notes (Dec 24, 2026)

- Environment: Python 3.12.4 virtualenv `V1` (macOS Apple Silicon, VS Code)
- Installed: `groq` (1.7.0), `python-dotenv` (1.2.4), plus `langchain` / `langgraph` in `V1`
- Entrypoint: `chatbot.py` using Groq `openai/gpt-oss-20b` with `messages` list memory, `reset`, and `exit`
- Config: `.env` containing `GROQ_API_KEY` (ignored via `.gitignore`)
