from typing import List
from openai import AzureOpenAI
from tenacity import retry, stop_after_attempt, wait_exponential


class EmbeddingModel:
    def __init__(
        self, api_key: str, api_version: str, azure_endpoint: str, deployment_name: str
    ):
        self.client = AzureOpenAI(
            api_key=api_key, api_version=api_version, azure_endpoint=azure_endpoint
        )
        self.deployment_name = deployment_name

    @retry(
        stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10)
    )
    def embed(self, text: str) -> List[float]:
        """Genera el embedding para un solo texto."""
        text = text.replace("\n", " ").strip()
        if not text:
            return []

        response = self.client.embeddings.create(input=text, model=self.deployment_name)
        return response.data[0].embedding

    @retry(
        stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10)
    )
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Genera embeddings para una lista de textos (más eficiente)."""
        clean_texts = [t.replace("\n", " ").strip() for t in texts]

        response = self.client.embeddings.create(
            input=clean_texts, model=self.deployment_name
        )
        return [data.embedding for data in response.data]
