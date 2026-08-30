from unittest.mock import MagicMock, patch

from app.agents.correction_agent import correction_agent
from app.models.translation import Correction, CorrectionResult


def test_correction_agent_returns_corrected_text_and_corrections():
    state = {
        "input_text": "She have a beautiful house.",
        "target_language": "Spanish",
        "translated_text": "Ella tiene una casa hermosa.",
        "corrected_text": "",
        "corrections": [],
    }

    mock_result = CorrectionResult(
        corrected_text="Ella tiene una casa hermosa.",
        corrections=[],
    )

    mock_structured_llm = MagicMock()
    mock_structured_llm.invoke.return_value = mock_result

    mock_llm = MagicMock()
    mock_llm.with_structured_output.return_value = mock_structured_llm

    with patch("app.agents.correction_agent.get_llm", return_value=mock_llm):
        result = correction_agent(state)

    assert result["corrected_text"] == "Ella tiene una casa hermosa."
    assert result["corrections"] == []
    mock_llm.with_structured_output.assert_called_once()


def test_correction_agent_returns_corrections_when_errors_exist():
    state = {
        "input_text": "She have a beautiful house.",
        "target_language": "Spanish",
        "translated_text": "Ella tiene una casa hermoso.",
        "corrected_text": "",
        "corrections": [],
    }

    mock_result = CorrectionResult(
        corrected_text="Ella tiene una casa hermosa.",
        corrections=[
            Correction(
                original="hermoso",
                suggestion="hermosa",
                reason="Gender agreement: casa is feminine.",
            )
        ],
    )

    mock_structured_llm = MagicMock()
    mock_structured_llm.invoke.return_value = mock_result

    mock_llm = MagicMock()
    mock_llm.with_structured_output.return_value = mock_structured_llm

    with patch("app.agents.correction_agent.get_llm", return_value=mock_llm):
        result = correction_agent(state)

    assert result["corrected_text"] == "Ella tiene una casa hermosa."
    assert len(result["corrections"]) == 1
    assert result["corrections"][0]["original"] == "hermoso"
