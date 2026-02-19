from abc import ABC, abstractmethod
from src.evaluation.llm_judge import LLMJudge


class BaseMetric(ABC):
    def __init__(self):
        self.judge = LLMJudge()

    @abstractmethod
    def measure(self, query: str, answer: str, context: list[str]) -> float:
        pass


class FaithfulnessMetric(BaseMetric):
    def measure(self, query: str, answer: str, context: list[str]) -> float:
        context_text = "\n".join(context)
        prompt = f"""
        Eres un auditor de RAG SQL. Tu misión es verificar si la Respuesta se basa en el Esquema de tablas proporcionado.
        
        ESQUEMA (Contexto):
        {context_text}
        
        RESPUESTA FINAL:
        {answer}
        
        REGLA: Si la respuesta menciona datos numéricos o nombres que coinciden con la lógica de las tablas del Esquema, puntúa 1.0. 
        Solo pon 0.0 si la respuesta habla de tablas o temas que NO están en el Esquema.
        
        Devuelve JSON: {{"score": float, "reason": str}}
        """
        result = self.judge.evaluate(prompt)
        return float(result.get("score", 0))


class AnswerRelevanceMetric(BaseMetric):
    def measure(self, query: str, answer: str, context: list[str]) -> float:
        prompt = f"""
        Analiza si la Respuesta soluciona la Pregunta del usuario.
        
        PREGUNTA: {query}
        RESPUESTA: {answer}
        
        REGLAS DE ORO:
        - Si la respuesta contiene el dato numérico correcto basado en la pregunta, pon 1.0.
        - No seas estricto con el formato, solo con la veracidad de la información.
        - Si la respuesta es una oración completa que responde a la duda, pon 1.0.
        
        Devuelve JSON: {{"score": float, "reason": str}}
        """
        result = self.judge.evaluate(prompt)
        return float(result.get("score", 0))
