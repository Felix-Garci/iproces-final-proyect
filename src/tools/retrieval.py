from pydantic import BaseModel, Field
from src.tools.base import Tool
from src.rag import rag_engine


class RAGInput(BaseModel):
    query: str = Field(
        description="Pregunta o concepto para buscar en el esquema de la base de datos."
    )


def search_schema(args: dict) -> str:
    """Función pura que conecta con tu RAG engine"""
    query = args.get("query")
    return rag_engine.retrieve_context(query)


schema_tool = Tool(
    name="search_database_schema",
    description="Usa esto para buscar tablas y columnas relevantes en la base de datos ANTES de escribir SQL.",
    parameters=RAGInput,
    func=search_schema,
)
