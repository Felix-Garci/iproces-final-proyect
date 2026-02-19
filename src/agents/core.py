import json
from typing import List
from openai import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

from src.config import settings
from src.tools.base import Tool


class Agent:
    def __init__(
        self, system_prompt: str, tools: List[Tool], model: str = settings.GROQ_MODEL
    ):
        self.client = OpenAI(
            api_key=settings.GROQ_API_KEY, base_url="https://api.groq.com/openai/v1"
        )
        self.model = model
        self.system_prompt = system_prompt
        self.tools = {t.name: t for t in tools}
        self.messages = []
        self.reset()

    def reset(self):
        self.messages = [{"role": "system", "content": self.system_prompt}]

    def run(self, user_input: str) -> str:
        self.messages.append({"role": "user", "content": user_input})

        for _ in range(5):
            response = self._call_llm()
            msg = response.choices[0].message

            if msg.tool_calls:
                self.messages.append(msg)
                for tool_call in msg.tool_calls:
                    result = self._execute_tool(tool_call)
                    self.messages.append(
                        {
                            "role": "tool",
                            "tool_call_id": tool_call.id,
                            "content": json.dumps(result),
                        }
                    )
            else:
                self.messages.append(msg)
                return msg.content
        return "Error: Loop limit reached"

    @retry(
        stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10)
    )
    def _call_llm(self):
        tools_schema = (
            [t.to_openai_format() for t in self.tools.values()] if self.tools else None
        )
        return self.client.chat.completions.create(
            model=self.model, messages=self.messages, tools=tools_schema
        )

    def _execute_tool(self, tool_call):
        name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)
        print(f"Ejecutando {name} con {args}...")
        return self.tools[name].execute(args)
