import requests
import os
import logging
from dotenv import load_dotenv

load_dotenv() 

logger = logging.getLogger("openrouter_client")

class OpenRouterClient:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        logger.info("OpenRouterClient inicializado.")