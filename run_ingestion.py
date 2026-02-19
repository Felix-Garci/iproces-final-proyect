import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.config import settings
from src.rag import rag_engine


def main():
    db_path = settings.SQLITE_DB_PATH

    if not os.path.exists(db_path):
        print(f"Error: No encuentro la base de datos en: {db_path}")
        return

    print(f"Iniciando ingesta desde: {db_path}")
    print(f"Guardando vectores en: {settings.CHROMA_PERSIST_DIR}")

    try:
        rag_engine.ingest_from_sqlite()
        print("\nIngesta completada")
    except Exception as e:
        print(f"\nOcurrió un error crítico: {e}")


if __name__ == "__main__":
    main()
