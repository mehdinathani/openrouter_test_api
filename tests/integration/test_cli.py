import pytest
from click.testing import CliRunner
import httpx
from src.cli.main import main

def test_cli_success(respx_mock, monkeypatch):
    # Mock environment variable
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-key")
    
    # Mock API response
    respx_mock.post("https://openrouter.ai/api/v1/chat/completions").mock(
        return_value=httpx.Response(200, json={
            "id": "test-id",
            "choices": [{"message": {"role": "assistant", "content": "Integration Success"}, "index": 0}],
            "model": "openai/gpt-3.5-turbo"
        })
    )
    
    runner = CliRunner()
    result = runner.invoke(main, ["Test Prompt"])
    
    assert result.exit_code == 0
    assert "Integration Success" in result.output

def test_cli_missing_api_key(monkeypatch):
    # Ensure environment variable is NOT set
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    
    runner = CliRunner()
    result = runner.invoke(main, ["Test Prompt"])
    
    assert result.exit_code == 1
    assert "Error: OPENROUTER_API_KEY is not set" in result.output

def test_cli_api_error(respx_mock, monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "test-key")
    
    respx_mock.post("https://openrouter.ai/api/v1/chat/completions").mock(
        return_value=httpx.Response(500, text="Internal Server Error")
    )
    
    runner = CliRunner()
    result = runner.invoke(main, ["Test Prompt"])
    
    assert result.exit_code == 1
    assert "Error: API Request failed with status 500" in result.output
    assert "Internal Server Error" in result.output
