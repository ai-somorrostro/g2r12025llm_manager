from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import logging

logger = logging.getLogger("llm_api")

class LLMRequest(BaseModel):
    prompt: str

def create_llm_router(client):
    router = APIRouter()
    
    # -------------------------
    #   MIXTRAL ENDPOINT
    # -------------------------
    @router.post("/mixtral")
    def llm_mixtral(req: LLMRequest):
        logger.info(f"[Mixtral] Petición recibida → prompt='{req.prompt}'")
        try:
            response = client.llm_mixtral(req.prompt)
            logger.info("[Mixtral] Respuesta enviada correctamente.")
            return {"model": "mixtral", "response": response}
        except Exception as e:
            logger.error(f"[Mixtral] Error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    # -------------------------
    #   GEMINI ENDPOINT
    # -------------------------
    @router.post("/gemini")
    def llm_gemini(req: LLMRequest):
        logger.info(f"[Gemini] Petición recibida → prompt='{req.prompt}'")
        try:
            response = client.llm_gemini(req.prompt)
            logger.info("[Gemini] Respuesta enviada correctamente.")
            return {"model": "Gemini", "response": response}
        except Exception as e:
            logger.error(f"[Gemini] Error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    return router