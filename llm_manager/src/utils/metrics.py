import logging
import time

logger = logging.getLogger("metrics")

class Metrics:
    def __init__(self):
        self.interactions = []

    def log_request(self, model_name: str, prompt: str):
        entry = {
            "model": model_name,
            "prompt": prompt,
            "timestamp": time.time()
        }
        logger.info(f"[{model_name}] Prompt enviado: {prompt}")
        self.interactions.append(entry)

    def log_response(self, model_name: str, response: str, tokens: int, elapsed: float):
        if self.interactions and self.interactions[-1]["model"] == model_name:
            self.interactions[-1].update({
                "response": response,
                "tokens": tokens,
                "elapsed": round(elapsed, 3)
            })
        logger.info(f"[{model_name}] Respuesta generada ({tokens} tokens, {elapsed:.2f}s)")