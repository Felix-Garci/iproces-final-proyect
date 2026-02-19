import pytest
from unittest.mock import MagicMock, patch
from src.rag.models.embedding_model import EmbeddingModel


@pytest.fixture
def mock_openai_client():
    with patch("src.rag.models.embedding_model.AzureOpenAI") as mock:
        yield mock


def test_embedding_initialization(mock_openai_client):
    """Prueba que el modelo se inicializa con las claves correctas."""
    model = EmbeddingModel(
        "fake-key", "2023-05-15", "https://fake.azure.com", "text-emb-3"
    )

    mock_openai_client.assert_called_once_with(
        api_key="fake-key",
        api_version="2023-05-15",
        azure_endpoint="https://fake.azure.com",
    )


def test_embed_single_text(mock_openai_client):
    """Prueba que el método .embed() procesa el texto y devuelve una lista."""
    mock_instance = mock_openai_client.return_value
    mock_response = MagicMock()
    mock_response.data[0].embedding = [0.1, 0.2, 0.3]
    mock_instance.embeddings.create.return_value = mock_response

    model = EmbeddingModel("k", "v", "e", "d")
    result = model.embed("Hello World")

    assert result == [0.1, 0.2, 0.3]
    mock_instance.embeddings.create.assert_called_once()
