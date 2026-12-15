# Translator + Corrector

## Descripción

Chatbot educativo que traduce un texto y luego corrige la traducción mediante un flujo de dos agentes orquestado con LangGraph:

1. **Agente de traducción:** traduce el texto al idioma elegido.
2. **Agente de corrección:** revisa la traducción y devuelve el texto corregido junto con la lista de correcciones.

El usuario escribe el texto, elige el idioma de destino (español, inglés, francés, portugués, italiano o alemán) y ve el original, la traducción, la versión corregida y las correcciones.

```text
Next.js  →  FastAPI  →  TranslationService  →  LangGraph (traducir → corregir)  →  LLM
```

## Stack tecnológico

### Backend

| Tecnología | Uso |
|---|---|
| Python 3.13 | Lenguaje (versión del entorno virtual local) |
| FastAPI | API REST |
| Uvicorn | Servidor ASGI |
| Pydantic / pydantic-settings | Validación de datos y configuración |
| python-dotenv | Variables de entorno |
| LangGraph | Orquestación de los agentes |
| LangChain (`langchain-core`, `langchain-openai`) | Integración con el LLM |

### Frontend

| Tecnología | Uso |
|---|---|
| JavaScript | Lenguaje |
| Next.js 15 | Framework web |
| React 19 | Interfaz de usuario |
| Tailwind CSS 3 | Estilos |
| PostCSS / Autoprefixer | Procesamiento de CSS |
| ESLint 9 | Análisis estático |

### Modelo de lenguaje

API compatible con OpenAI, configurada por defecto para **OpenRouter** (modelo `openai/gpt-4o-mini`). El modelo y la URL se cambian con las variables `OPENAI_MODEL` y `OPENAI_BASE_URL`.

### Pruebas

pytest, pytest-asyncio y httpx.
