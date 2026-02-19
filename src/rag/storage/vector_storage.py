import chromadb
from typing import List, Dict, Any
from pathlib import Path


class VectorStore:
    def __init__(
        self,
        persist_directory: str = "./chroma_db",
        collection_name: str = "sql_schema",
    ):
        """
        Inicializa la base de datos vectorial ChromaDB.
        """
        Path(persist_directory).mkdir(parents=True, exist_ok=True)

        self.client = chromadb.PersistentClient(path=persist_directory)

        self.collection = self.client.get_or_create_collection(
            name=collection_name, metadata={"hnsw:space": "cosine"}
        )

    def add(
        self,
        ids: List[str],
        texts: List[str],
        embeddings: List[List[float]],
        metadatas: List[Dict[str, Any]],
    ):
        """Añade documentos a la colección en batches."""
        if not ids:
            return

        batch_size = 1000
        total = len(ids)

        for i in range(0, total, batch_size):
            end = min(i + batch_size, total)
            self.collection.upsert(  
                ids=ids[i:end],
                documents=texts[i:end],
                embeddings=embeddings[i:end],
                metadatas=metadatas[i:end],
            )
            print(f"   Stored batch {i} to {end}")

    def search(
        self, query_embedding: List[float], top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """Busca los documentos más similares al vector de consulta."""
        results = self.collection.query(
            query_embeddings=[query_embedding], n_results=top_k
        )

        formatted_results = []
        if results["ids"]:
            for i in range(len(results["ids"][0])):
                formatted_results.append(
                    {
                        "id": results["ids"][0][i],
                        "text": results["documents"][0][i],
                        "metadata": results["metadatas"][0][i]
                        if results["metadatas"]
                        else {},
                        "score": results["distances"][0][
                            i
                        ],  
                    }
                )

        return formatted_results

    def count(self) -> int:
        """Devuelve el número total de documentos."""
        return self.collection.count()
