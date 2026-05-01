import pytest
import httpx
from src.api.client import OpenRouterClient
from src.config import Config
from src.models import ChatCompletionRequest, Message

@pytest.mark.asyncio
async def test_get_chat_completion_success(respx_mock):
    config = Config(api_key="test-key")
    client = OpenRouterClient(config)
    
    request = ChatCompletionRequest(
        model="test-model",
        messages=[Message(role="user", content="Hello")]
    )
    
    mock_response = {
        "id": "test-id",
        "choices": [
            {
                "message": {"role": "assistant", "content": "Hi there!"},
                "index": 0,
                "finish_reason": "stop"
            }
        ],
        "model": "test-model",
        "usage": {"total_tokens": 10}
    }
    
    respx_mock.post("https://openrouter.ai/api/v1/chat/completions").mock(
        return_value=httpx.Response(200, json=mock_response)
    )
    
    response = await client.get_chat_completion(request)
    
    assert response.id == "test-id"
    assert response.choices[0].message.content == "Hi there!"

@pytest.mark.asyncio
async def test_get_chat_completion_custom_model(respx_mock):
    config = Config(api_key="test-key")
    client = OpenRouterClient(config)
    
    custom_model = "anthropic/claude-2"
    request = ChatCompletionRequest(
        model=custom_model,
        messages=[Message(role="user", content="Hello")]
    )
    
    route = respx_mock.post("https://openrouter.ai/api/v1/chat/completions").mock(
        return_value=httpx.Response(200, json={
            "id": "test-id",
            "choices": [{"message": {"role": "assistant", "content": "Hi"}, "index": 0}],
            "model": custom_model
        })
    )
    
    await client.get_chat_completion(request)
    
    # Verify the request body contained the custom model
    import json
    request_data = json.loads(route.calls.last.request.content)
    assert request_data["model"] == custom_model

@pytest.mark.asyncio
async def test_get_chat_completion_error(respx_mock):
    config = Config(api_key="test-key")
    client = OpenRouterClient(config)
    
    request = ChatCompletionRequest(
        model="test-model",
        messages=[Message(role="user", content="Hello")]
    )
    
    respx_mock.post("https://openrouter.ai/api/v1/chat/completions").mock(
        return_value=httpx.Response(401, text="Unauthorized")
    )
    
    with pytest.raises(httpx.HTTPStatusError) as excinfo:
        await client.get_chat_completion(request)
    
    assert "401" in str(excinfo.value)
