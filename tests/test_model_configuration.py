"""The model is configurable without changing the scientific execution path."""
import json
from tectonverse.ai import planner


def test_planner_uses_explicit_model_environment(monkeypatch):
    seen = {}

    class Responses:
        def create(self, **kwargs):
            seen.update(kwargs)
            return type("Response", (), {"output_text": json.dumps({"plot_type": "map"})})()

    class Client:
        def __init__(self, **kwargs):
            self.responses = Responses()

    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("OPENAI_MODEL", "account-model")
    monkeypatch.setattr(planner, "OpenAI", Client)
    assert planner.plan_task("Map temperature") == {"plot_type": "map"}
    assert seen["model"] == "account-model"
