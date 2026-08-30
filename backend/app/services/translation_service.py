from app.graph.translation_graph import translation_graph
from app.models.translation import Correction, TranslationRequest, TranslationResponse


class TranslationService:
    """
    Orchestrates the translation workflow.

    La FastAPI route delega en este servicio en lugar de llamar directamente a los agentes.
    El servicio crea el estado inicial, ejecuta el workflow LangGraph,
    y asigna el estado final a una TranslationResponse.
    """

    def translate(self, request: TranslationRequest) -> TranslationResponse:
        initial_state = {
            "input_text": request.text,
            "target_language": request.target_language,
            "translated_text": "",
            "corrected_text": "",
            "corrections": [],
        }

        # LangGraph ejecuta todos los nodos en orden: translate → correct
        final_state = translation_graph.invoke(initial_state)

        corrections = [Correction(**c) for c in final_state["corrections"]]

        return TranslationResponse(
            original_text=request.text,
            translated_text=final_state["translated_text"],
            corrected_text=final_state["corrected_text"],
            corrections=corrections,
        )
