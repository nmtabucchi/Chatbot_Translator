from pathlib import Path

from app.config.llm import get_llm
from app.graph.state import TranslationState
from app.models.translation import CorrectionResult


def _load_prompt(filename: str) -> str:
    prompt_path = Path(__file__).parent.parent / "prompts" / filename
    return prompt_path.read_text(encoding="utf-8")


def correction_agent(state: TranslationState) -> dict:
    """
    LangGraph node: Correction Agent.

    This node reads translated_text from the State (produced by the Translation Agent),
    reviews it for grammar, spelling, and naturalness errors, and writes
    corrected_text and corrections back into the State.
    """
    prompt_template = _load_prompt("corrector.txt")
    prompt = prompt_template.format(
        input_text=state["input_text"],
        target_language=state["target_language"],
        translated_text=state["translated_text"],
    )

    llm = get_llm()

    # Structured output ensures the LLM returns data compatible with our Pydantic models,
    # avoiding fragile manual JSON parsing.
    structured_llm = llm.with_structured_output(CorrectionResult)
    result: CorrectionResult = structured_llm.invoke(prompt)

    return {
        "corrected_text": result.corrected_text,
        "corrections": [c.model_dump() for c in result.corrections],
    }
