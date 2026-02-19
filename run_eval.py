import re

from src.agents import create_sql_generator, create_sql_executor
from src.evaluation.evaluator import RAGEvaluator, EvaluationExample
from src.evaluation.metrics import FaithfulnessMetric, AnswerRelevanceMetric


def extract_sql(text):
    match = re.search(r"```sql\s*(.*?)\s*```", text, re.DOTALL)
    return match.group(1) if match else text


def run_evaluation():
    print("Configurando agentes...")

    generator = create_sql_generator()
    executor = create_sql_executor()

    evaluator = RAGEvaluator(metrics=[FaithfulnessMetric(), AnswerRelevanceMetric()])

    test_cases = [
        {"query": "¿Cuántas canciones tiene AC/DC?"},
        {"query": "Lista los 3 países con más facturas"},
        {"query": "Dime el total de ventas en 2010"},
        {"query": "¿Quién es el cliente que más ha gastado?"},
    ]

    examples = []

    for case in test_cases:
        query = case["query"]
        print(f"Procesando: '{query}'")

        generator.reset()
        executor.reset()

        sql_response = generator.run(f"Genera SQL para: {query}")
        sql_query = extract_sql(sql_response)

        retrieved_contexts = []
        for msg in generator.messages:
            if hasattr(msg, "role"):
                role = msg.role
                content = msg.content
            else:
                role = msg.get("role")
                content = msg.get("content")

            if role == "tool" and content and "CREATE TABLE" in str(content):
                retrieved_contexts.append(str(content))

        if sql_query and "SELECT" in sql_query.upper():
            exec_prompt = f"Consulta: {sql_query}\nPregunta original: {query}\nEjecuta y responde."
            try:
                final_answer = executor.run(exec_prompt)
            except Exception as e:
                final_answer = f"Error en ejecucion: {str(e)}"

        else:
            final_answer = "Error: No se generó SQL válido."

        examples.append(
            EvaluationExample(
                query=query, answer=str(final_answer), contexts=retrieved_contexts
            )
        )

    evaluator.evaluate(examples)
    evaluator.print_report()


if __name__ == "__main__":
    run_evaluation()
