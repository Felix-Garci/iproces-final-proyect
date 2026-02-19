import sqlite3
import json
from typing import List
from pathlib import Path
from .domain import SchemaSource, TableSchema


class SQLiteSource(SchemaSource):
    def __init__(self, db_path: str):
        self.db_path = db_path

    def load(self) -> List[TableSchema]:
        if not Path(self.db_path).exists():
            raise FileNotFoundError(f"Database not found at {self.db_path}")

        schemas = []
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT name, sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
            )
            for name, ddl in cursor.fetchall():
                if ddl:
                    schemas.append(
                        TableSchema(
                            table_name=name,
                            ddl=ddl.strip(),
                            metadata={"source_type": "sqlite", "path": self.db_path},
                        )
                    )
        return schemas


class JsonFileSource(SchemaSource):
    def __init__(self, file_path: str):
        self.file_path = file_path

    def load(self) -> List[TableSchema]:
        path = Path(self.file_path)
        if not path.exists():
            raise FileNotFoundError(f"Schema file not found at {self.file_path}")

        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)

        return [
            TableSchema(
                table_name=item["name"],
                ddl=item["ddl"],
                metadata={"source_type": "json_file", "path": self.file_path},
            )
            for item in data
        ]
