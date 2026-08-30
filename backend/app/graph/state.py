from typing import TypedDict


class TranslationState(TypedDict):
    """
    LangGraph State: the shared data structure that flows between nodes.

    Each node reads the fields it needs and returns a dict with updated fields.
    LangGraph merges the returned dict back into the State automatically.
    """

    input_text: str
    target_language: str
    translated_text: str
    corrected_text: str
    corrections: list
