from langgraph.graph import END, START, StateGraph

from app.graph.state import TranslationState


def test_graph_executes_translate_then_correct():
    translate_called = []
    correct_called = []

    def mock_translate(state):
        translate_called.append(True)
        return {"translated_text": "Tengo un auto rojo."}

    def mock_correct(state):
        correct_called.append(True)
        assert state["translated_text"] == "Tengo un auto rojo."
        return {
            "corrected_text": "Tengo un auto rojo.",
            "corrections": [],
        }

    builder = StateGraph(TranslationState)
    builder.add_node("translate", mock_translate)
    builder.add_node("correct", mock_correct)
    builder.add_edge(START, "translate")
    builder.add_edge("translate", "correct")
    builder.add_edge("correct", END)
    graph = builder.compile()

    initial_state = {
        "input_text": "I have a red car.",
        "target_language": "Spanish",
        "translated_text": "",
        "corrected_text": "",
        "corrections": [],
    }

    final_state = graph.invoke(initial_state)

    assert len(translate_called) == 1
    assert len(correct_called) == 1
    assert final_state["translated_text"] == "Tengo un auto rojo."
    assert final_state["corrected_text"] == "Tengo un auto rojo."
    assert final_state["corrections"] == []
