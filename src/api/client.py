import httpx
from src.config import Config
from src.models import ChatCompletionRequest, ChatCompletionResponse, Message

class OpenRouterClient:
    def __init__(self, config: Config):
        self.config = config
        self.headers = {
            "Authorization": f"Bearer {self.config.api_key}",
            "Content-Type": "application/json"
        }

    async def get_chat_completion(self, request: ChatCompletionRequest) -> ChatCompletionResponse:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.config.base_url}/chat/completions",
                headers=self.headers,
                json=request.to_dict(),
                timeout=30.0
            )
            
            if response.status_code != 200:
                # Basic error handling as per T010
                error_msg = f"API Error {response.status_code}: {response.text}"
                raise httpx.HTTPStatusError(error_msg, request=response.request, response=response)
                
            return ChatCompletionResponse.from_dict(response.json())
