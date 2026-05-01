import os
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv

@dataclass
class Config:
    api_key: str
    base_url: str = "https://openrouter.ai/api/v1"

def load_config() -> Config:
    """
    Loads configuration from environment variables, optionally using a .env file.
    Raises ValueError if the OPENROUTER_API_KEY is missing.
    """
    load_dotenv()
    
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY is not set in environment or .env file.")
    
    return Config(api_key=api_key)
