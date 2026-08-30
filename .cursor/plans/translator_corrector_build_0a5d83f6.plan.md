---
name: Translator Corrector Build
overview: Build the full Translator + Corrector educational project from [Prompt.md](D:\Proyectos\Chatbot Translator\Prompt.md) in the current workspace, using LangGraph for agent orchestration, FastAPI backend, Next.js (JS-only) frontend, and GPT-5 as the default OpenAI model.
todos:
  - id: scaffold
    content: Create project structure, .gitignore, and root README skeleton
    status: completed
  - id: backend-config
    content: Implement settings.py, llm.py, .env.example, requirements.txt, and Pydantic models
    status: completed
  - id: prompts-agents
    content: Create translator/corrector prompts and both agent node functions with GPT-5 LLM
    status: completed
  - id: langgraph
    content: Implement TranslationState, translation_graph.py (START→translate→correct→END), and TranslationService
    status: completed
  - id: fastapi
    content: Implement main.py, CORS, POST /api/translate route with error handling
    status: completed
  - id: backend-tests
    content: Write pytest suite with mocked OpenAI calls for agents, graph, and API
    status: completed
  - id: frontend
    content: Scaffold Next.js (JS-only) + Tailwind, components, translationApi.js, and page.js
    status: completed
  - id: docs-validate
    content: Write docs/architecture.md, finalize READMEs, run tests and integration check
    status: completed
isProject: false
---

# Translator + Corrector — Full Implementation Plan

## Context

- **Workspace**: `[D:\Proyectos\Chatbot Translator](D:\Proyectos\Chatbot Translator)` (currently only contains `[Prompt.md](D:\Proyectos\Chatbot Translator\Prompt.md)`)
- **Scope**: Full stack per spec — backend, frontend, tests, README, architecture docs
- **Model**: `OPENAI_MODEL=gpt-5` (from your `--model openai/gpt-5` flag)
- **Constraint fix**: Prompt section 0 references a wrong path; project will be created in the current workspace with `backend/` and `frontend/` at root level

## Architecture

```mermaid
flowchart TD
    User[User] --> Frontend[Next.js Frontend]
    Frontend -->|"POST /api/translate"| FastAPI[FastAPI Route]
    FastAPI --> Service[TranslationService]
    Service --> Graph[LangGraph Compiled Graph]
    Graph --> TranslateNode[translate node]
    TranslateNode --> CorrectNode[correct node]
    TranslateNode --> TranslationAgent[Translation Agent]
    CorrectNode --> CorrectionAgent[Correction Agent]
    TranslationAgent --> OpenAI[GPT-5 via OpenAI API]
    CorrectionAgent --> OpenAI
    Graph --> Service
    Service --> FastAPI
    FastAPI --> Frontend
```



**Data flow through LangGraph State:**

```text
START → translate (writes translated_text) → correct (writes corrected_text + corrections) → END
```

Shared state fields: `input_text`, `target_language`, `translated_text`, `corrected_text`, `corrections`

---

## Phase 1 — Project scaffolding

Create root structure:

```text
backend/
frontend/
docs/
.gitignore
README.md
```

`**.gitignore**`: Python (`__pycache__`, `.env`, `venv/`), Node (`node_modules/`, `.next/`), IDE files.

No extra folders beyond the spec.

---

## Phase 2 — Backend configuration and models

### 2.1 Settings — `[backend/app/config/settings.py](backend/app/config/settings.py)`

- Use `pydantic-settings` + `python-dotenv`
- Load `OPENAI_API_KEY` and `OPENAI_MODEL` (default: `gpt-5`)
- Optional: `CORS_ORIGINS=http://localhost:3000`

### 2.2 Environment — `[backend/.env.example](backend/.env.example)`

```text
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-5
```

### 2.3 Pydantic models — `[backend/app/models/translation.py](backend/app/models/translation.py)`


| Model                                                | Fields                                                              |
| ---------------------------------------------------- | ------------------------------------------------------------------- |
| `TranslationRequest`                                 | `text`, `target_language`                                           |
| `Correction`                                         | `original`, `suggestion`, `reason`                                  |
| `TranslationResponse`                                | `original_text`, `translated_text`, `corrected_text`, `corrections` |
| `CorrectionResult` (internal, for structured output) | `corrected_text`, `corrections`                                     |


### 2.4 Dependencies — `[backend/requirements.txt](backend/requirements.txt)`

```
fastapi
uvicorn[standard]
pydantic
pydantic-settings
python-dotenv
langgraph
langchain-openai
langchain-core
pytest
httpx
pytest-asyncio
```

Use LangChain only where needed (LLM client + structured output).

---

## Phase 3 — Prompts and LLM helper

### 3.1 Prompt files

- `[backend/app/prompts/translator.txt](backend/app/prompts/translator.txt)` — professional translator, infer source language, preserve meaning, no extra commentary
- `[backend/app/prompts/corrector.txt](backend/app/prompts/corrector.txt)` — professional corrector, fix real errors only, return structured corrections

Load prompts from disk at runtime (not hardcoded in agent functions).

### 3.2 Shared LLM factory — `[backend/app/config/llm.py](backend/app/config/llm.py)` (small helper)

```python
from langchain_openai import ChatOpenAI
from app.config.settings import settings

def get_llm():
    return ChatOpenAI(model=settings.openai_model, api_key=settings.openai_api_key)
```

Single place to configure GPT-5; agents reuse it.

---

## Phase 4 — Agents

### 4.1 Translation Agent — `[backend/app/agents/translation_agent.py](backend/app/agents/translation_agent.py)`

- LangGraph **node function**: `(state) -> dict` returning `{"translated_text": ...}`
- Reads `input_text` + `target_language` from state
- Invokes `get_llm()` with translator prompt
- Returns plain text translation only (no correction logic)
- Educational comments on single responsibility and state mutation

### 4.2 Correction Agent — `[backend/app/agents/correction_agent.py](backend/app/agents/correction_agent.py)`

- LangGraph node function returning `{"corrected_text": ..., "corrections": ...}`
- Reads `translated_text` + `target_language` from state
- Uses **structured output** via `llm.with_structured_output(CorrectionResult)` — avoids manual JSON parsing
- If no errors, returns same text with empty corrections list

---

## Phase 5 — LangGraph

### 5.1 State — `[backend/app/graph/state.py](backend/app/graph/state.py)`

```python
from typing import TypedDict

class TranslationState(TypedDict):
    input_text: str
    target_language: str
    translated_text: str
    corrected_text: str
    corrections: list
```

### 5.2 Graph — `[backend/app/graph/translation_graph.py](backend/app/graph/translation_graph.py)`

```python
from langgraph.graph import StateGraph, START, END

builder = StateGraph(TranslationState)
builder.add_node("translate", translation_agent)
builder.add_node("correct", correction_agent)
builder.add_edge(START, "translate")
builder.add_edge("translate", "correct")
builder.add_edge("correct", END)
graph = builder.compile()
```

No conditional edges or loops in v1.

---

## Phase 6 — Service and API

### 6.1 Translation Service — `[backend/app/services/translation_service.py](backend/app/services/translation_service.py)`

- `TranslationService.translate(request: TranslationRequest) -> TranslationResponse`
- Builds initial state from request
- Invokes compiled graph with `graph.invoke(initial_state)`
- Maps final state to `TranslationResponse`
- Route must **not** call agents directly

### 6.2 FastAPI app — `[backend/app/main.py](backend/app/main.py)`

- CORS restricted to `http://localhost:3000`
- Include translation router
- Basic health endpoint optional (`GET /health`)

### 6.3 Route — `[backend/app/api/routes/translation.py](backend/app/api/routes/translation.py)`

- `POST /api/translate` — validates with Pydantic, delegates to service
- Error handling: empty text → 422; OpenAI failures → 502 with safe message (no secrets/stack traces)

---

## Phase 7 — Backend tests

All tests use **mocks** — no real OpenAI calls.


| File                                                                                 | What to test                                                              |
| ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------- |
| `[backend/tests/test_translation_agent.py](backend/tests/test_translation_agent.py)` | Agent reads state, calls LLM mock, returns `translated_text`              |
| `[backend/tests/test_correction_agent.py](backend/tests/test_correction_agent.py)`   | Agent returns `corrected_text` + `corrections` via structured output mock |
| `[backend/tests/test_translation_graph.py](backend/tests/test_translation_graph.py)` | Graph executes `START → translate → correct → END` with mocked agents     |
| `[backend/tests/test_translation_api.py](backend/tests/test_translation_api.py)`     | Valid request, invalid request, empty text, controlled error              |


Use `pytest` + `httpx.AsyncClient` (or `TestClient`) with dependency injection or patch `get_llm`/graph where needed.

---

## Phase 8 — Frontend (JavaScript only)

### 8.1 Setup — `[frontend/](frontend/)`

- Next.js App Router with `**.js` / `.jsx` only** — no `.ts` / `.tsx`
- Tailwind CSS configured in `[frontend/app/globals.css](frontend/app/globals.css)`
- `[frontend/.env.example](frontend/.env.example)`: `NEXT_PUBLIC_API_URL=http://localhost:8000`

### 8.2 Components


| Component                                                          | Responsibility                                                  |
| ------------------------------------------------------------------ | --------------------------------------------------------------- |
| `[LanguageSelector.js](frontend/components/LanguageSelector.js)`   | Dropdown: Spanish, English, French, Portuguese, Italian, German |
| `[Chat.js](frontend/components/Chat.js)`                           | Textarea + submit button, loading guard (prevent double submit) |
| `[TranslationResult.js](frontend/components/TranslationResult.js)` | Shows original, translation, correction, corrections list       |
| `[Message.js](frontend/components/Message.js)`                     | Simple display helper if needed                                 |


### 8.3 API client — `[frontend/services/translationApi.js](frontend/services/translationApi.js)`

- Single `translateText(text, targetLanguage)` function
- Calls `POST ${API_URL}/api/translate`
- Throws user-friendly errors (no stack traces shown)

### 8.4 Page — `[frontend/app/page.js](frontend/app/page.js)`

- Composes all components
- Manages loading, error, and result state
- Simple functional layout matching the ASCII mockup in the spec

---

## Phase 9 — Documentation

### 9.1 Root README — `[README.md](README.md)`

- Project purpose, architecture diagram, LangGraph concepts (State, Node, Edge, Graph, Agent)
- Install steps for backend + frontend
- Env vars: `OPENAI_API_KEY`, `OPENAI_MODEL=gpt-5`
- Run commands and test instructions

### 9.2 Architecture doc — `[docs/architecture.md](docs/architecture.md)`

- Request flow, LangGraph flow, component responsibilities, state schema, future phases (Reviewer Agent, conditional edges, streaming — documented only, not implemented)

### 9.3 Backend README — `[backend/README.md](backend/README.md)`

- Focused backend setup and `uvicorn app.main:app --reload --port 8000`

---

## Phase 10 — Validation and integration

Run sequentially after implementation:

1. `cd backend && pip install -r requirements.txt && pytest`
2. Start backend: `uvicorn app.main:app --reload --port 8000`
3. `cd frontend && npm install && npm run dev`
4. Manual test: `"She have a beautiful house"` → Spanish → verify full response chain
5. Verify no `.ts`/`.tsx` files exist in frontend
6. Verify no hardcoded API keys

---

## Key technical decisions


| Decision          | Choice                                     | Rationale                                                    |
| ----------------- | ------------------------------------------ | ------------------------------------------------------------ |
| LLM client        | `langchain-openai` ChatOpenAI              | Minimal LangChain usage; integrates with structured output   |
| Default model     | `gpt-5`                                    | Per your model flag; overridable via env                     |
| Graph nodes       | Plain functions                            | Spec allows functions over classes for clarity               |
| Correction output | `with_structured_output(CorrectionResult)` | Spec requires structured output; avoids fragile JSON parsing |
| State type        | `TypedDict`                                | Standard LangGraph pattern, easy to study                    |
| Frontend          | Next.js App Router + Tailwind, JS only     | Matches spec constraints                                     |


## Out of scope (documented only)

- Database, Redis, Docker, auth, RAG, MCP, streaming, Reviewer Agent, conditional edges

