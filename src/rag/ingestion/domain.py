from abc import ABC, abstractmethod
from pydantic import BaseModel, Field
from typing import List


class TableSchema(BaseModel):
    table_name: str = Field(description="Nombre de la tabla")
    ddl: str = Field(description="La sentencia CREATE TABLE completa")
    metadata: dict = Field(
        default_factory=dict, description="Metadatos extra (origen, dueño, etc)"
    )


class SchemaSource(ABC):
    """Interfaz para cualquier fuente de datos de esquemas."""

    @abstractmethod
    def load(self) -> List[TableSchema]:
        """Debe devolver una lista de objetos TableSchema."""
        pass
