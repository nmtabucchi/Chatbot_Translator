from unittest.mock import MagicMock, patch

from langchain_core.messages import AIMessage

from app.agents.translation_agent import translation_agent


def test_translation_agent_returns_translated_text():
    state = {
        "input_text": "I have a red car.",
        "target_language": "Spanish",
        "translated_text": "",
        "corrected_text": "",
        "corrections": [],
    }

    mock_llm = MagicMock()
    mock_llm.invoke.return_value = AIMessage(content="Tengo un auto rojo.")

    with patch("app.agents.translation_agent.get_llm", return_value=mock_llm):
        result = translation_agent(state)

    assert result["translated_text"] == "Tengo un auto rojo."
    mock_llm.invoke.assert_called_once()

    call_args = mock_llm.invoke.call_args[0][0]
    assert len(call_args) == 1
    assert "I have a red car." in call_args[0].content
    assert "Spanish" in call_args[0].content


def test_translation_agent_uses_target_language():
    state = {
        "input_text": "Hello world.",
        "target_language": "French",
        "translated_text": "",
        "corrected_text": "",
        "corrections": [],
    }

    mock_llm = MagicMock()
    mock_llm.invoke.return_value = AIMessage(content="Bonjour le monde.")

    with patch("app.agents.translation_agent.get_llm", return_value=mock_llm):
        result = translation_agent(state)

    assert result["translated_text"] == "Bonjour le monde."
