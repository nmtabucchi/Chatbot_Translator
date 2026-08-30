from langgraph.graph import END, START, StateGraph

from app.agents.correction_agent import correction_agent
from app.agents.translation_agent import translation_agent
from app.graph.state import TranslationState


def build_translation_graph():
    """
    Construye y compila el workflow de LangGraph.

    Flow:
        START → traducir (Translation Agent) → corregir (Correction Agent) → END

    Cada `add_node` registra una función de agente como un paso en el grafo.
    `add_edge` define el orden de ejecución entre los nodos.
    `compile()` produce un objeto de grafo ejecutable.
    """
    builder = StateGraph(TranslationState)

    builder.add_node("translate", translation_agent)
    builder.add_node("correct", correction_agent)

    builder.add_edge(START, "translate")
    builder.add_edge("translate", "correct")
    builder.add_edge("correct", END)

    return builder.compile()


# Instancia de graph compilada utilizada por el Translation Service.
translation_graph = build_translation_graph()
