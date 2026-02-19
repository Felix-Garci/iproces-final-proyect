from .domain import SchemaSource
from ..storage.vector_storage import VectorStore
from ..models.embedding_model import EmbeddingModel


class SchemaIngestionService:
    def __init__(self, vector_store: VectorStore, embedding_model: EmbeddingModel):
        self.vector_store = vector_store
        self.embedding_model = embedding_model

    def ingest(self, source: SchemaSource):
        """
        Ingesta datos desde CUALQUIER fuente válida hacia el VectorStore.
        """
        print(f"Iniciando ingesta usando fuente: {source.__class__.__name__}")

        schemas = source.load()
        if not schemas:
            print("⚠️ No se encontraron esquemas en la fuente.")
            return

        print(f"Procesando {len(schemas)} tablas...")

        ids = [s.table_name for s in schemas]
        documents = [s.ddl for s in schemas]
        metadatas = [s.metadata for s in schemas]

        print("Generando embeddings...")
        embeddings = []
        for doc in documents:
            embeddings.append(self.embedding_model.embed(doc))

        print("Guardando en ChromaDB...")
        self.vector_store.add(
            ids=ids, texts=documents, embeddings=embeddings, metadatas=metadatas
        )
        print("Ingesta finalizada.")
