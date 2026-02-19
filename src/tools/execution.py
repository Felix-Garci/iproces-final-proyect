import sqlite3
from typing import Any, Dict
from pydantic import BaseModel, Field
from src.tools.base import Tool
from src.config import settings


class SQLExecutionInput(BaseModel):
    query: str = Field(
        description="Consulta SQL SELECT válida a ejecutar en la base de datos (dialecto SQLite)."
    )


def execute_sql_impl(args: Dict[str, Any]) -> Dict[str, Any]:
    """
    Ejecuta una query SQL en la base de datos Chinook.
    """
    query = args.get("query", "")
    print(f"[Ejecución] SQL: {query}")

    if not query.strip().upper().startswith("SELECT"):
        return {"error": "Solo se permiten consultas SELECT por seguridad."}

    try:
        with sqlite3.connect(
            f"file:{settings.SQLITE_DB_PATH}?mode=ro", uri=True
        ) as conn:
            cursor = conn.cursor()
            cursor.execute(query)

            if cursor.description:
                columns = [col[0] for col in cursor.description]
            else:
                columns = []

            rows = cursor.fetchall()

            limit = 10
            is_truncated = len(rows) > limit
            truncated_rows = rows[:limit]

            return {
                "columns": columns,
                "data": truncated_rows,
                "total_rows_found": len(rows),
                "warning": "Resultados truncados a 10 filas para no saturar el chat."
                if is_truncated
                else None,
            }

    except sqlite3.Error as e:
        return {"error": f"Error de SQLite: {str(e)}"}
    except Exception as e:
        return {"error": f"Error desconocido: {str(e)}"}


sql_tool = Tool(
    name="execute_sql",
    description="Ejecuta consultas SQL en la base de datos y devuelve los resultados. Úsala después de entender el esquema.",
    parameters=SQLExecutionInput,
    func=execute_sql_impl,
)
