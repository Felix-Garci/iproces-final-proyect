import pytest
from unittest.mock import MagicMock, patch
from src.rag.storage.vector_storage import VectorStore


@pytest.fixture
def mock_chroma_client():
    with patch("src.rag.storage.vector_storage.chromadb.PersistentClient") as mock:
        yield mock


def test_add_documents(mock_chroma_client):
    """Prueba que .add() llama a upsert en ChromaDB."""
    mock_collection = MagicMock()
    mock_chroma_client.return_value.get_or_create_collection.return_value = (
        mock_collection
    )

    store = VectorStore(persist_directory="./test_db")

    ids = ["table1"]
    texts = ["CREATE TABLE..."]
    embeddings = [[0.1, 0.2]]
    metadatas = [{"type": "schema"}]

    store.add(ids, texts, embeddings, metadatas)

    mock_collection.upsert.assert_called_once_with(
        ids=ids, documents=texts, embeddings=embeddings, metadatas=metadatas
    )
