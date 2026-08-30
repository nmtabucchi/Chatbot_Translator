from pydantic import BaseModel, Field


class TranslationRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Text to translate")
    target_language: str = Field(..., min_length=1, description="Target language")


class Correction(BaseModel):
    original: str
    suggestion: str
    reason: str


class CorrectionResult(BaseModel):
    """Internal model used for structured output from the Correction Agent."""

    corrected_text: str
    corrections: list[Correction] = Field(default_factory=list)


class TranslationResponse(BaseModel):
    original_text: str
    translated_text: str
    corrected_text: str
    corrections: list[Correction]
