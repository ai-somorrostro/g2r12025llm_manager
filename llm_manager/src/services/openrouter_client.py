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
    
    # ------------------------------
    #   MIXTRAL 8x7B
    # ------------------------------
    def llm_mixtral(self, prompt: str) -> str:
        model = os.getenv("LLM_MODEL_MIXTRAL")

        logger.info(f"[Mixtral] Enviando prompt al modelo '{model}': {prompt}")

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
            logger.info(f"[Mixtral] Status code recibido: {response.status_code}")
            response.raise_for_status()

            data = response.json()
            resultado = data["choices"][0]["message"]["content"]
            logger.info("[Mixtral] Respuesta recibida correctamente.")
            return resultado

        except Exception as e:
            logger.exception("[Mixtral] Error")
            return f"[Mixtral] Error: {e}"
    
    # ------------------------------
    #   QWEN 2.5
    # ------------------------------
    def llm_gemini(self, prompt: str) -> str:
        model = os.getenv("LLM_MODEL_GEMINI")

        logger.info(f"[Gemini] Enviando prompt al modelo '{model}': {prompt}")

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
            logger.info(f"[Gemini] Status code recibido: {response.status_code}")
            response.raise_for_status()

            data = response.json()
            resultado = data["choices"][0]["message"]["content"]
            logger.info("[Gemini] Respuesta recibida correctamente.")
            return resultado

        except Exception as e:
            logger.exception("[Gemini] Error")
            return f"[Gemini] Error: {e}"