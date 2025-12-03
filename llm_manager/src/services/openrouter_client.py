import requests
import os
import logging
import time
from utils.metrics import Metrics
from utils.history import save_history
from dotenv import load_dotenv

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

    def _send_prompt(self, model: str, prompt: str, model_name: str) -> str:
        metrics.log_request(model_name, prompt)
        start_time = time.time()

        payload = {
            "model": model,
            "messages": [{"role": "user", "content": prompt}]
        }

        try:
            response = requests.post(
                self.base_url,
                headers=self.headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            resultado = data["choices"][0]["message"]["content"]

            tokens = len(resultado.split())
            elapsed = time.time() - start_time
            metrics.log_response(model_name, resultado, tokens, elapsed)
            save_history(model_name, prompt, resultado, tokens)

            logger.info(f"[{model_name}] Respuesta recibida ({tokens} tokens, {elapsed:.2f}s).")
            return resultado

        except Exception as e:
            logger.exception(f"[{model_name}] Error")
            return f"[{model_name}] Error: {e}"

    # Modelos existentes
    def llm_mixtral(self, prompt: str) -> str:
        model = os.getenv("LLM_MODEL_MIXTRAL")
        return self._send_prompt(model, prompt, "Mixtral")

    def llm_gemini(self, prompt: str) -> str:
        model = os.getenv("LLM_MODEL_GEMINI")
        return self._send_prompt(model, prompt, "Gemini")

    def llm_gpt35(self, prompt: str) -> str:
        model = os.getenv("LLM_MODEL_GPT35")
        return self._send_prompt(model, prompt, "GPT-3.5")

    def llm_mistral(self, prompt: str) -> str:
        model = os.getenv("LLM_MODEL_MISTRAL")
        return self._send_prompt(model, prompt, "Mistral")

    def llm_llama3(self, prompt: str) -> str:
        model = os.getenv("LLM_MODEL_LLAMA3")
        return self._send_prompt(model, prompt, "LLaMA-3")