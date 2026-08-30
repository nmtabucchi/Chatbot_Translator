# Architecture — Translator + Corrector

## 1. General Diagram

```text
┌─────────────┐     HTTP POST      ┌──────────────┐
│   Frontend  │ ─────────────────► │   FastAPI    │
│  (Next.js)  │ ◄───────────────── │   Backend    │
└─────────────┘     JSON Response  └──────┬───────┘
                                            │
                                            ▼
                                   ┌────────────────┐
                                   │ Translation    │
                                   │ Service        │
                                   └───────┬────────┘
                                           │
                                           ▼
                                   ┌────────────────┐
                                   │ LangGraph      │
                                   │ (compiled)     │
                                   └───────┬────────┘
                                           │
                          ┌────────────────┴────────────────┐
                          ▼                                 ▼
                 ┌─────────────────┐              ┌─────────────────┐
                 │ Translation     │              │ Correction      │
                 │ Agent (node)    │─────────────►│ Agent (node)    │
                 └─────────────────┘              └─────────────────┘
                          │                                 │
                          └────────────┬────────────────────┘
                                       ▼
                                   OpenAI GPT-5
```

## 2. Request Flow

1. User enters text and selects target language in the frontend.
2. Frontend calls `POST /api/translate` via `translationApi.js`.
3. FastAPI route validates the request with Pydantic (`TranslationRequest`).
4. Route delegates to `TranslationService.translate()`.
5. Service builds initial LangGraph State and invokes the compiled graph.
6. Graph executes nodes in order: `translate` → `correct`.
7. Service maps final State to `TranslationResponse`.
8. Frontend displays original, translation, correction, and corrections list.

## 3. LangGraph Flow

```text
START
  │
  ▼
translate (Translation Agent)
  │  writes: translated_text
  ▼
correct (Correction Agent)
  │  writes: corrected_text, corrections
  ▼
END
```

No conditional edges or loops in v1.

## 4. Component Responsibilities

| Component | File | Responsibility |
|---|---|---|
| Route | `backend/app/api/routes/translation.py` | HTTP endpoint, error handling |
| Service | `backend/app/services/translation_service.py` | Orchestrates graph execution |
| Graph | `backend/app/graph/translation_graph.py` | Defines nodes and edges |
| State | `backend/app/graph/state.py` | Shared TypedDict for workflow data |
| Translation Agent | `backend/app/agents/translation_agent.py` | Translates text via LLM |
| Correction Agent | `backend/app/agents/correction_agent.py` | Reviews and corrects via structured output |
| Settings | `backend/app/config/settings.py` | Environment configuration |
| LLM Factory | `backend/app/config/llm.py` | Creates shared ChatOpenAI instance |
| API Client | `frontend/services/translationApi.js` | Centralized HTTP calls |

## 5. State Schema

```python
class TranslationState(TypedDict):
    input_text: str        # Original user text
    target_language: str   # Desired output language
    translated_text: str   # Set by Translation Agent
    corrected_text: str    # Set by Correction Agent
    corrections: list      # Set by Correction Agent
```

## 6. Translation Agent

- **Input**: `input_text`, `target_language` from State
- **Output**: `translated_text`
- **Prompt**: `backend/app/prompts/translator.txt`
- **LLM call**: Plain text generation (no structured output needed)

## 7. Correction Agent

- **Input**: `input_text`, `target_language`, `translated_text` from State
- **Output**: `corrected_text`, `corrections`
- **Prompt**: `backend/app/prompts/corrector.txt`
- **LLM call**: Structured output via `with_structured_output(CorrectionResult)`

## 8. Frontend/Backend Communication

- **Protocol**: HTTP REST
- **Endpoint**: `POST /api/translate`
- **Request**: `{ "text": "...", "target_language": "Spanish" }`
- **Response**: `{ "original_text", "translated_text", "corrected_text", "corrections" }`
- **CORS**: Backend allows `http://localhost:3000`

## 9. Architectural Decisions

| Decision | Rationale |
|---|---|
| LangGraph for orchestration | Educational focus on agent workflows |
| Separate agents | Single responsibility per agent |
| TypedDict State | Standard LangGraph pattern, easy to study |
| Structured output for correction | Reliable parsing, Pydantic-compatible |
| Service layer | Route doesn't call agents directly |
| Prompts in text files | Separated from Python code |
| Mocked tests | No dependency on real OpenAI API for CI |
| JavaScript-only frontend | Per project spec, no TypeScript |
| GPT-5 default model | Configurable via `OPENAI_MODEL` env var |

## 10. Future Improvements

### Phase 2 — Reviewer Agent

Add a third agent that validates the correction:

```text
Translation → Correction → Reviewer → END
```

### Phase 3 — Conditional Edges

Reviewer can send work back to Correction if quality is insufficient:

```text
Reviewer → (correct) END
Reviewer → (incorrect) Correction
```

### Phase 4 — Conversation Mode

Maintain chat history in State for multi-turn interactions.

### Phase 5 — History

Persist past translations (requires database).

### Phase 6 — Multiple Modes

Support Translate-only, Correct-only, Translate+Correct, Explain Correction.

### Phase 7 — Streaming

Stream partial results to the frontend as agents complete.
