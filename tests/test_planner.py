import pytest

from tectonverse.ai.planner import _validate_api_key


def test_api_key_rejects_chinese_placeholder():
    with pytest.raises(RuntimeError, match="non-ASCII"):
        _validate_api_key("你的 OpenAI API Key")


def test_api_key_rejects_empty_value():
    with pytest.raises(RuntimeError, match="not set"):
        _validate_api_key(None)


def test_api_key_accepts_ascii_key_shape():
    assert _validate_api_key("sk-proj-demo123") == "sk-proj-demo123"
