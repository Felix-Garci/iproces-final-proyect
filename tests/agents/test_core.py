import pytest
from unittest.mock import MagicMock, patch
from src.agents.core import Agent
from src.tools.base import Tool
from pydantic import BaseModel


class MockParams(BaseModel):
    x: int


def mock_func(args):
    return {"result": args["x"] * 2}


mock_tool = Tool(
    name="double_number",
    description="Doubles a number",
    parameters=MockParams,
    func=mock_func,
)


@pytest.fixture
def mock_openai_client():
    with patch("src.agents.core.OpenAI") as mock:
        yield mock


def test_agent_initialization(mock_openai_client):
    """Verifica que el agente se inicia con herramientas."""
    agent = Agent(system_prompt="Test", tools=[mock_tool])
    assert "double_number" in agent.tools


def test_agent_tool_execution_loop(mock_openai_client):
    """
    Simula un flujo completo:
    1. Usuario pregunta.
    2. LLM decide usar herramienta 'double_number'.
    3. Agente ejecuta herramienta.
    4. Agente envía resultado al LLM.
    """
    agent = Agent(system_prompt="Test", tools=[mock_tool])

    mock_tool_call = MagicMock()
    mock_tool_call.id = "call_123"
    mock_tool_call.function.name = "double_number"
    mock_tool_call.function.arguments = '{"x": 5}'

    mock_msg_1 = MagicMock()
    mock_msg_1.tool_calls = [mock_tool_call]
    mock_msg_1.content = None

    mock_msg_2 = MagicMock()
    mock_msg_2.tool_calls = None
    mock_msg_2.content = "El resultado es 10"

    mock_openai_client.return_value.chat.completions.create.side_effect = [
        MagicMock(choices=[MagicMock(message=mock_msg_1)]),
        MagicMock(choices=[MagicMock(message=mock_msg_2)]),
    ]

    response = agent.run("Cuanto es el doble de 5?")

    assert response == "El resultado es 10"

    assert len(agent.messages) == 5

    tool_msg = agent.messages[3]
    assert tool_msg["role"] == "tool"
    assert tool_msg["content"] == '{"result": 10}'
