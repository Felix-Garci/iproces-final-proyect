from typing import Optional

from .ingestion.service import SchemaIngestionService
from .ingestion.sources import SQLiteSource
from .models.embedding_model import EmbeddingModel
from .storage.vector_storage import VectorStore
from ..config import settings


class RAGEngine:
    """
    Fachada principal para interactuar con el sistema RAG.
    Maneja tanto la ingesta (escritura) como la recuperación (lectura).
    """

    def __init__(self):
        self.embedding_model = EmbeddingModel(
            api_key=settings.AZURE_OPENAI_API_KEY,
            api_version=settings.AZURE_OPENAI_API_VERSION,
            azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
            deployment_name=settings.AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME,
        )

        self.vector_store = VectorStore(
            persist_directory=settings.CHROMA_PERSIST_DIR,
            collection_name=settings.CHROMA_COLLECTION,
        )

        self._ingestion_service = SchemaIngestionService(
            self.vector_store, self.embedding_model
        )

    def ingest_from_sqlite(self, db_path: Optional[str] = None):
        """Método público para ingestar desde SQLite."""
        target_path = db_path or settings.SQLITE_DB_PATH
        print(f"Ingestando esquema desde: {target_path}")
        source = SQLiteSource(target_path)
        self._ingestion_service.ingest(source)

    def retrieve_context(self, query: str, top_k: int = 5) -> str:
        """
        Método público para buscar contexto.
        Devuelve un string formateado listo para inyectar en el Prompt del LLM.
        """
        query_vec = self.embedding_model.embed(query)

        results = self.vector_store.search(query_vec, top_k=top_k)

        if not results:
            return "No schema information found."

        context_parts = []
        for res in results:
            table_name = res.get("metadata", {}).get("table_name", "Unknown Table")
            ddl = res.get("text", "")
            context_parts.append(f"-- Table: {table_name}\n{ddl}")

        return "\n\n".join(context_parts)


rag_engine = RAGEngine()
