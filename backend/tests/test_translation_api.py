from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from openai import OpenAIError

from app.main import app
from app.models.translation import Correction, TranslationResponse

client = TestClient(app)


def test_translate_valid_request():
    mock_response = TranslationResponse(
        original_text="I have a red car.",
        translated_text="Tengo un auto rojo.",
        corrected_text="Tengo un auto rojo.",
        corrections=[],
    )

    with patch(
        "app.api.routes.translation._service.translate",
        return_value=mock_response,
    ):
        response = client.post(
            "/api/translate",
            json={"text": "I have a red car.", "target_language": "Spanish"},
        )

    assert response.status_code == 200
    data = response.json()
    assert data["original_text"] == "I have a red car."
    assert data["translated_text"] == "Tengo un auto rojo."
    assert data["corrected_text"] == "Tengo un auto rojo."
    assert data["corrections"] == []


def test_translate_empty_text_returns_422():
    response = client.post(
        "/api/translate",
        json={"text": "", "target_language": "Spanish"},
    )
    assert response.status_code == 422


def test_translate_missing_fields_returns_422():
    response = client.post("/api/translate", json={"text": "Hello"})
    assert response.status_code == 422


def test_translate_openai_error_returns_502():
    with patch(
        "app.api.routes.translation._service.translate",
        side_effect=OpenAIError("API error"),
    ):
        response = client.post(
            "/api/translate",
            json={"text": "Hello world.", "target_language": "Spanish"},
        )

    assert response.status_code == 502
    assert "Unable to translate" in response.json()["detail"]


def test_translate_with_corrections():
    mock_response = TranslationResponse(
        original_text="She have a beautiful house.",
        translated_text="Ella tiene una casa hermoso.",
        corrected_text="Ella tiene una casa hermosa.",
        corrections=[
            Correction(
                original="hermoso",
                suggestion="hermosa",
                reason="Gender agreement.",
            )
        ],
    )

    with patch(
        "app.api.routes.translation._service.translate",
        return_value=mock_response,
    ):
        response = client.post(
            "/api/translate",
            json={
                "text": "She have a beautiful house.",
                "target_language": "Spanish",
            },
        )

    assert response.status_code == 200
    data = response.json()
    assert len(data["corrections"]) == 1
    assert data["corrections"][0]["original"] == "hermoso"


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
