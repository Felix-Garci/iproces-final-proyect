import re
from rich.console import Console
from rich.prompt import Prompt
from rich.markdown import Markdown

from src.agents import create_sql_generator, create_reviewer, create_sql_executor

console = Console()


def extract_sql(text: str) -> str:
    """Extrae el bloque de código SQL de la respuesta del LLM."""
    match = re.search(r"```sql\s*(.*?)\s*```", text, re.DOTALL)
    if match:
        return match.group(1)

    if "SELECT" in text.upper():
        return text
    return ""


def main():
    try:
        generator = create_sql_generator()
        reviewer = create_reviewer()
        executor = create_sql_executor()
    except Exception as e:
        console.print(f"[bold red]Error al iniciar agentes:[/bold red] {e}")
        return

    console.clear()

    while True:
        generator.reset()
        reviewer.reset()
        executor.reset()

        question = Prompt.ask("\n[bold green]Usuario[/bold green]")

        if question.lower() in ["exit", "quit", "salir"]:
            console.print("[yellow]¡Hasta la próxima![/yellow]")
            break

        if not question.strip():
            continue

        try:
            with console.status(
                "[bold blue]1. Generando plan SQL...[/bold blue]", spinner="dots"
            ):
                gen_response = generator.run(
                    f"Genera una consulta SQL para: {question}"
                )
                sql_query = extract_sql(gen_response)

            if not sql_query:
                console.print("[red]El generador no produjo una consulta válida.[/red]")
                continue

            console.print(f"\n[dim]Propuesta:[/dim]\n[cyan]{sql_query}[/cyan]")

            with console.status(
                "[bold yellow]2. Auditando seguridad...[/bold yellow]", spinner="dots"
            ):
                review_response = reviewer.run(
                    f"Analiza esta consulta SQL. Si es segura (SELECT), responde solo 'APROBADO'. "
                    f"Si es peligrosa (DROP, DELETE, UPDATE), explica por qué.\n\nSQL: {sql_query}"
                )

            if "APROBADO" not in review_response.upper():
                console.print("[bold red]OPERACIÓN CANCELADA POR SEGURIDAD[/bold red]")
                continue

            with console.status(
                "[bold green]3. Ejecutando y analizando datos...[/bold green]",
                spinner="dots",
            ):
                exec_prompt = (
                    f"Consulta SQL Autorizada: {sql_query}\n"
                    f"Pregunta Original del Usuario: {question}\n"
                    "Ejecuta la consulta, obtén los datos y responde al usuario."
                )
                final_answer = executor.run(exec_prompt)

            console.print("\n[bold purple]Respuesta Final:[/bold purple]")
            console.print(Markdown(final_answer))
            console.rule()

        except Exception as e:
            console.print(f"[bold red]Error crítico en el proceso:[/bold red] {e}")


if __name__ == "__main__":
    main()
