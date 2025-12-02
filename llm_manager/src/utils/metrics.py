import time
import logging

logger = logging.getLogger("metrics")

class Metrics:
    def __init__(self):
        self.requests = 0
        self.responses = 0

    def log_request(self, model_name: str, prompt: str):
        self.requests += 1
        logger.info(f"[{model_name}] Nueva solicitud → prompt='{prompt}'")

    def log_response(self, model_name: str, response: str, tokens: int, elapsed_time: float):
        self.responses += 1
        logger.info(
            f"[{model_name}] Respuesta enviada ({tokens} tokens, {elapsed_time:.2f}s)"
        )
