from src.agents.basic_agent import run_agent


def test_run_agent_placeholder():
    response = run_agent("learn agents")
    assert "learn agents" in response
