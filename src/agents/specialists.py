from src.agents.core import Agent
from src.tools.retrieval import schema_tool
from src.tools.execution import sql_tool


def create_sql_generator():
    """
    Crea un agente que SOLO sabe leer el esquema y escribir SQL,
    pero no tiene permisos para ejecutar (Sandbox).
    """
    prompt = """Eres un Generador de SQL.
    PASOS:
    1. Usa 'search_database_schema' para ver las tablas.
    2. Responde UNICAMENTE con la query SQL en un bloque: ```sql ... ```
    
    REGLA DE ORO: No generes texto extra, solo la llamada a la función o la query final.
    """

    return Agent(
        system_prompt=prompt,
        tools=[schema_tool],
        model="llama-3.3-70b-versatile",
    )


def create_reviewer():
    prompt = """Eres un auditor de seguridad. Revisa el SQL generado por otros agentes
    y asegúrate de que no tenga DROP, DELETE o inyecciones raras."""

    return Agent(
        system_prompt=prompt,
        tools=[],
        model="llama-3.1-8b-instant",
    )


def create_sql_executor():
    """
    Crea un agente Ejecutor.
    Su trabajo NO es inventar SQL, sino ejecutar la que le dan y explicar los datos.
    """
    prompt = """Eres un Analista de Datos. Tu función es ejecutar SQL y presentar resultados.
    
    REGLAS DE FORMATO:
    1. Si la consulta devuelve filas, presenta los datos en una TABLA Markdown.
    2. Después de la tabla, añade un breve comentario interpretando los resultados.
    3. Si no hay resultados, indícalo claramente."""

    return Agent(
        system_prompt=prompt,
        tools=[sql_tool],
        model="llama-3.3-70b-versatile",
    )
