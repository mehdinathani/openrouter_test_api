from typing import List, Dict, Optional
from dataclasses import dataclass, field

@dataclass
class Message:
    role: str
    content: str

@dataclass
class ChatCompletionRequest:
    model: str
    messages: List[Message]
    
    def to_dict(self) -> Dict:
        return {
            "model": self.model,
            "messages": [{"role": m.role, "content": m.content} for m in self.messages]
        }

@dataclass
class Choice:
    message: Message
    index: int
    finish_reason: Optional[str] = None

@dataclass
class ChatCompletionResponse:
    id: str
    choices: List[Choice]
    model: str
    usage: Dict = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: Dict) -> "ChatCompletionResponse":
        choices = [
            Choice(
                message=Message(**c["message"]),
                index=c["index"],
                finish_reason=c.get("finish_reason")
            )
            for c in data["choices"]
        ]
        return cls(
            id=data["id"],
            choices=choices,
            model=data["model"],
            usage=data.get("usage", {})
        )
