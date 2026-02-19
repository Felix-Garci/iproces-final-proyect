from dataclasses import dataclass
from typing import Any, Callable, Type
from pydantic import BaseModel


@dataclass
class Tool:
    name: str
    description: str
    parameters: Type[BaseModel]
    func: Callable[[dict[str, Any]], Any]

    def to_openai_format(self) -> dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters.model_json_schema(),
            },
        }

    def execute(self, arguments: dict[str, Any]) -> Any:
        try:
            return self.func(arguments)
        except Exception as e:
            return {"error": str(e)}
