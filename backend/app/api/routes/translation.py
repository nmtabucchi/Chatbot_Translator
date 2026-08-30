import logging

from fastapi import APIRouter, HTTPException
from openai import OpenAIError

from app.models.translation import TranslationRequest, TranslationResponse
from app.services.translation_service import TranslationService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["translation"])

_service = TranslationService()


@router.post("/translate", response_model=TranslationResponse)
def translate(request: TranslationRequest) -> TranslationResponse:
    """
    Traduce y corrige texto usando el LangGraph agent workflow.

    Route → Service → Graph → Agents
    """
    try:
        return _service.translate(request)
    except OpenAIError as exc:
        logger.error("OpenAI API error: %s", exc)
        raise HTTPException(
            status_code=502,
            detail="Unable to translate the text. Please try again.",
        ) from exc
    except Exception as exc:
        logger.error("Unexpected error during translation: %s", exc)
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred. Please try again.",
        ) from exc
