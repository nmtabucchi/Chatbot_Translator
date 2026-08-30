# Translator + Corrector

Educational chatbot that translates text and corrects the translation using a two-agent LangGraph workflow.

## Architecture

```text
Frontend (Next.js)
   ↓ HTTP
FastAPI
   ↓
Translation Service
   ↓
LangGraph
   ↓
Translation Agent → Correction Agent
```

## LangGraph Concepts

- **State**: Shared data passed between nodes (`input_text`, `translated_text`, etc.)
- **Node**: A step in the workflow (each agent is a node)
- **Edge**: Connection between nodes defining execution order
- **Graph**: Compiled workflow orchestrating agents
- **Agent**: LLM-powered function with a single responsibility

## Installation

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
copy .env.example .env       # Add your OPENAI_API_KEY
```

### Frontend

```bash
cd frontend
npm install
copy .env.example .env.local
```

## Configuration

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key |
| `OPENAI_MODEL` | Model name (default: `gpt-5`) |
| `NEXT_PUBLIC_API_URL` | Backend URL (default: `http://localhost:8000`) |

## Running

**Backend** (port 8000):

```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

**Frontend** (port 3000):

```bash
cd frontend
npm run dev
```

## Tests

```bash
cd backend
pytest
```

## Documentation

See [docs/architecture.md](docs/architecture.md) for detailed architecture and design decisions.
