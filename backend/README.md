# Backend — Translator + Corrector

FastAPI backend with LangGraph agent orchestration.

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` and set your `OPENAI_API_KEY`.

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

API docs available at http://localhost:8000/docs

## Tests

```bash
pytest
```

All tests use mocks — no real OpenAI calls required.

## Environment Variables

| Variable | Default | Description |
|---|---|---|
| `OPENAI_API_KEY` | (required) | OpenAI API key |
| `OPENAI_MODEL` | `gpt-5` | Model to use for agents |
| `CORS_ORIGINS` | `http://localhost:3000` | Allowed frontend origins |
