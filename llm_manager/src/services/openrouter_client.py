import requests
import os
import logging
import time
from dotenv import load_dotenv
from utils.metrics import Metrics

load_dotenv() 

logger = logging.getLogger("openrouter_client")
metrics = Metrics()

class OpenRouterClient:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        logger.info("OpenRouterClient inicializado.")

    def _call_model(self, model_env: str, prompt: str, model_name: str) -> str:
        model = os.getenv(model_env)
        metrics.log_request(model_name, prompt)
        payload = {
            "model": model,
            "messages": [{"role": "user", "content": prompt}]
        }

        start = time.time()
        try:
            response = requests.post(self.base_url, headers=self.headers, json=payload, timeout=30)
            response.raise_for_status()
            data = response.json()
            result = data["choices"][0]["message"]["content"]
            tokens = data.get("usage", {}).get("total_tokens", len(result.split()))  # fallback
            elapsed = time.time() - start
            metrics.log_response(model_name, result, tokens, elapsed)
            return result
        except Exception as e:
            logger.exception(f"[{model_name}] Error")
            raise e

    def llm_mixtral(self, prompt: str) -> str:
        try:
            return self._call_model("LLM_MODEL_MIXTRAL", prompt, "Mixtral")
        except Exception:
            logger.warning("[Mixtral] Fallback a Gemini")
            return self.llm_gemini(prompt)

    def llm_gemini(self, prompt: str) -> str:
        return self._call_model("LLM_MODEL_GEMINI", prompt, "Gemini")