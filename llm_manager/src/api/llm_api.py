from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import logging

logger = logging.getLogger("llm_api")

class LLMRequest(BaseModel):
    prompt: str

def create_llm_router(client):
    router = APIRouter()

    @router.post("/mixtral")
    def llm_mixtral(req: LLMRequest):
        try:
            response = client.llm_mixtral(req.prompt)
            return {"model": "Mixtral", "response": response}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @router.post("/gemini")
    def llm_gemini(req: LLMRequest):
        try:
            response = client.llm_gemini(req.prompt)
            return {"model": "Gemini", "response": response}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @router.post("/gpt35")
    def llm_gpt35(req: LLMRequest):
        try:
            response = client.llm_gpt35(req.prompt)
            return {"model": "GPT-3.5", "response": response}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @router.post("/mistral")
    def llm_mistral(req: LLMRequest):
        try:
            response = client.llm_mistral(req.prompt)
            return {"model": "Mistral", "response": response}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    return router
