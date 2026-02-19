import os
from pathlib import Path
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()

SRC_ROOT = Path(__file__).resolve().parent


class Settings(BaseSettings):
    SQLITE_DB_PATH: str = os.getenv("DATA_BASE_PATH", "data/chinook.db")
    CHROMA_PERSIST_DIR: str = str(SRC_ROOT / "rag" / "chroma_db")
    CHROMA_COLLECTION: str = "sql_schema"

    AZURE_OPENAI_API_KEY: str = os.getenv("AZURE_OPENAI_API_KEY", "")
    AZURE_OPENAI_ENDPOINT: str = os.getenv("AZURE_OPENAI_ENDPOINT", "")
    AZURE_OPENAI_API_VERSION: str = os.getenv("AZURE_OPENAI_API_VERSION", "2023-05-15")
    AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME: str = os.getenv(
        "AZURE_OPENAI_EMBEDDING_DEPLOYMENT_NAME", "text-embedding-3-large"
    )

    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL: str = "llama-3.3-70b-versatile"


settings = Settings()
