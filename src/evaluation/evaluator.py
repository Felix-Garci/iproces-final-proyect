# src/evaluation/evaluator.py
from dataclasses import dataclass
from typing import List, Any
import pandas as pd
from rich.console import Console
from rich.table import Table

console = Console()


@dataclass
class EvaluationExample:
    query: str
    answer: str
    contexts: List[str]


class RAGEvaluator:
    def __init__(self, metrics: List[Any]):
        self.metrics = metrics
        self.results = []

    def evaluate(self, examples: List[EvaluationExample]):
        console.print("\n[bold blue]Iniciando Ronda de Evaluación...[/bold blue]")

        for i, ex in enumerate(examples):
            row = {"query": ex.query, "answer": ex.answer[:50] + "..."}
            console.print(f"   Eval: {ex.query}")

            for metric in self.metrics:
                metric_name = metric.__class__.__name__
                score = metric.measure(ex.query, ex.answer, ex.contexts)
                row[metric_name] = score

            self.results.append(row)

    def print_report(self):
        if not self.results:
            return

        df = pd.DataFrame(self.results)

        table = Table(title="Reporte de Evaluación de IA")
        table.add_column("Query", style="cyan")
        table.add_column("Faithfulness", justify="right")
        table.add_column("Relevance", justify="right")

        avg_faith = df["FaithfulnessMetric"].mean()
        avg_rel = df["AnswerRelevanceMetric"].mean()

        for res in self.results:
            table.add_row(
                res["query"],
                f"{res['FaithfulnessMetric']:.2f}",
                f"{res['AnswerRelevanceMetric']:.2f}",
            )

        console.print(table)
        console.print(
            f"\n[bold green]Promedio Faithfulness:[/bold green] {avg_faith:.2f}"
        )
        console.print(
            f"[bold green]Promedio Relevance:[/bold green]    {avg_rel:.2f}\n"
        )
