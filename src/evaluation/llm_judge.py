import json
from src.config import settings
from openai import OpenAI


class LLMJudge:
    def __init__(self):
        self.client = OpenAI(
            base_url="https://api.groq.com/openai/v1", api_key=settings.GROQ_API_KEY
        )
        self.model = "llama-3.3-70b-versatile"

    def evaluate(self, prompt: str) -> dict:
        """
        Envía un prompt de evaluación y espera un JSON con score y reason.
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "Eres un juez imparcial de sistemas de IA. Responde SIEMPRE en formato JSON.",
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0,
                response_format={"type": "json_object"},
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            print(f"Error del Juez: {e}")
            return {"score": 0, "reason": "Error en la evaluación"}
