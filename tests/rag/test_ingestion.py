import pytest
from unittest.mock import MagicMock
from src.rag.ingestion.service import SchemaIngestionService
from src.rag.ingestion.domain import TableSchema


def test_ingestion_flow():
    """
    Verifica el flujo completo:
    Source -> Service -> Embedding -> VectorStore
    """
    mock_vector_store = MagicMock()
    mock_embedding_model = MagicMock()
    mock_source = MagicMock()

    mock_source.load.return_value = [
        TableSchema(table_name="Users", ddl="CREATE TABLE Users...", metadata={})
    ]
    mock_embedding_model.embed.return_value = [0.1, 0.1, 0.1]

    service = SchemaIngestionService(mock_vector_store, mock_embedding_model)

    service.ingest(mock_source)

    mock_source.load.assert_called_once()

    mock_embedding_model.embed.assert_called()

    mock_vector_store.add.assert_called_once()

    call_args = mock_vector_store.add.call_args
    assert call_args.kwargs["ids"] == ["Users"]
    assert call_args.kwargs["texts"] == ["CREATE TABLE Users..."]
