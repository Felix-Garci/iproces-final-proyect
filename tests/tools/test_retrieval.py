from unittest.mock import patch
from src.tools.retrieval import schema_tool


@patch("src.tools.retrieval.rag_engine")
def test_schema_search_tool_calls_rag(mock_rag_engine):
    """
    Verifica que la herramienta 'search_database_schema'
    llame a rag_engine.retrieve_context con los argumentos correctos.
    """
    mock_rag_engine.retrieve_context.return_value = "CREATE TABLE MockTable..."

    args = {"query": "clientes en brasil"}
    result = schema_tool.execute(args)

    mock_rag_engine.retrieve_context.assert_called_once_with("clientes en brasil")
    assert result == "CREATE TABLE MockTable..."
