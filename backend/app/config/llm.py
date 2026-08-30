from langchain_openai import ChatOpenAI

from app.config.settings import settings


def get_llm() -> ChatOpenAI:
    """Crea una instancia del LLM configurada para OpenAI u OpenRouter desde la env."""
    llm_kwargs = {
        "model": settings.openai_model,
        "api_key": settings.openai_api_key,
        "base_url": settings.openai_base_url,
    }

    if "openrouter.ai" in settings.openai_base_url:
        llm_kwargs["default_headers"] = {
            "HTTP-Referer": settings.openrouter_site_url,
            "X-Title": settings.openrouter_app_name,
        }

    return ChatOpenAI(**llm_kwargs)
