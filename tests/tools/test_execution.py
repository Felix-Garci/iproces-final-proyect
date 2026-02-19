import sqlite3
from unittest.mock import patch, MagicMock
from src.tools.execution import sql_tool


def test_sql_execution_select_success():
    """Prueba que un SELECT válido devuelve datos."""

    with patch("sqlite3.connect") as mock_connect:
        mock_cursor = MagicMock()
        mock_connect.return_value.__enter__.return_value.cursor.return_value = (
            mock_cursor
        )

        mock_cursor.description = [("Name", None), ("Age", None)]
        mock_cursor.fetchall.return_value = [("Alice", 30), ("Bob", 25)]

        result = sql_tool.execute({"query": "SELECT Name, Age FROM Users"})

        assert result["columns"] == ["Name", "Age"]
        assert len(result["data"]) == 2
        mock_cursor.execute.assert_called_with("SELECT Name, Age FROM Users")


def test_sql_execution_security_block():
    """Prueba que DROP/DELETE son bloqueados antes de llamar a la DB."""

    result = sql_tool.execute({"query": "DROP TABLE Users;"})

    assert "error" in result
    assert "Solo se permiten consultas SELECT" in result["error"]


def test_sql_execution_error_handling():
    """Prueba que si SQLite falla, la herramienta devuelve el error limpio."""

    with patch("sqlite3.connect") as mock_connect:
        mock_cursor = MagicMock()
        mock_connect.return_value.__enter__.return_value.cursor.return_value = (
            mock_cursor
        )

        mock_cursor.execute.side_effect = sqlite3.OperationalError(
            "no such table: FakeTable"
        )

        result = sql_tool.execute({"query": "SELECT * FROM FakeTable"})

        assert "error" in result
        assert "Error de SQLite" in result["error"]
