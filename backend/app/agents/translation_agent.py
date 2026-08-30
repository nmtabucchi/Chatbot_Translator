from pathlib import Path

from langchain_core.messages import HumanMessage

from app.config.llm import get_llm
from app.graph.state import TranslationState


def _load_prompt(filename: str) -> str:
    prompt_path = Path(__file__).parent.parent / "prompts" / filename
    return prompt_path.read_text(encoding="utf-8")


def translation_agent(state: TranslationState) -> dict:
    """
    LangGraph node: Translation Agent.

    Este nodo se encarga ÚNICAMENTE de traducir el texto de entrada.
    Lee `input_text` y `target_language` del State compartido,
    invoca el LLM y escribe el resultado en `translated_text`.
    La corrección la gestiona un nodo independiente posterior.
    """
    prompt_template = _load_prompt("translator.txt")
    prompt = prompt_template.format(
        input_text=state["input_text"],
        target_language=state["target_language"],
    )

    llm = get_llm()
    response = llm.invoke([HumanMessage(content=prompt)])

    # El texto traducido se almacena en el estado para que el Correction Agent pueda utilizarlo.
    return {"translated_text": response.content.strip()}
