from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import logging
import os
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import psutil

load_dotenv()

logger = logging.getLogger("llm_api")

#process = psutil.Process(os.getpid())

# --- Modelo de embeddings ---
model = SentenceTransformer(os.getenv("EMBEDDING_MODEL"))
model2 = SentenceTransformer(os.getenv("EMBEDDING_MODEL2"))
model3 = SentenceTransformer(os.getenv("EMBEDDING_MODEL3"))
model4 = SentenceTransformer(os.getenv("EMBEDDING_MODEL4"))

# --- Request models ---
class LLMRequest(BaseModel):
    prompt: str

class EmbedRequest(BaseModel):
    text: str

# --- Router ---
def create_llm_router(client):
    router = APIRouter()

    @router.post("/mixtral")
    def llm_mixtral(req: LLMRequest):
        try:
            return {"model": "Mixtral", "response": client.llm_mixtral(req.prompt)}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @router.post("/gemini")
    def llm_gemini(req: LLMRequest):
        try:
            return {"model": "Gemini", "response": client.llm_gemini(req.prompt)}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @router.post("/gpt35")
    def llm_gpt35(req: LLMRequest):
        try:
            return {"model": "GPT-3.5", "response": client.llm_gpt35(req.prompt)}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @router.post("/mistral")
    def llm_mistral(req: LLMRequest):
        try:
            return {"model": "Mistral", "response": client.llm_mistral(req.prompt)}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @router.post("/llama3")
    def llm_llama3(req: LLMRequest):
        try:
            return {"model": "LLaMA-3", "response": client.llm_llama3(req.prompt)}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    # --- NUEVO ENDPOINT /embed ---
    @router.post("/embed")
    def embed(req: EmbedRequest):
        try:
            text = req.text
            if not text:
                raise HTTPException(status_code=400, detail="El campo 'text' no puede estar vacío")

            vector = model.encode(text).tolist()
            process = psutil.Process()
            ram_used_mb = process.memory_info().rss / 1024 / 1024  # memoria en MB

            return {
                "embedding": vector,
                "ram_used_mb": ram_used_mb
            }

        except Exception as e:
            import traceback
            print(traceback.format_exc())
            raise HTTPException(status_code=500, detail=str(e))


    @router.post("/embed2")
    def embed2(req: EmbedRequest):
        try:
            text = req.text
            if not text:
                raise HTTPException(status_code=400, detail="El campo 'text' no puede estar vacío")

            vector = model2.encode(text).tolist()
            process = psutil.Process()
            ram_used_mb = process.memory_info().rss / 1024 / 1024

            return {
                "embedding": vector,
                "ram_used_mb": ram_used_mb
            }

        except Exception as e:
            import traceback
            print(traceback.format_exc())
            raise HTTPException(status_code=500, detail=str(e))


    @router.post("/embed3")
    def embed3(req: EmbedRequest):
        try:
            text = req.text
            if not text:
                raise HTTPException(status_code=400, detail="El campo 'text' no puede estar vacío")

            vector = model3.encode(text).tolist()
            process = psutil.Process()
            ram_used_mb = process.memory_info().rss / 1024 / 1024

            return {
                "embedding": vector,
                "ram_used_mb": ram_used_mb
            }

        except Exception as e:
            import traceback
            print(traceback.format_exc())
            raise HTTPException(status_code=500, detail=str(e))


    @router.post("/embed4")
    def embed4(req: EmbedRequest):
        try:
            text = req.text
            if not text:
                raise HTTPException(status_code=400, detail="El campo 'text' no puede estar vacío")

            vector = model4.encode(text).tolist()
            process = psutil.Process()
            ram_used_mb = process.memory_info().rss / 1024 / 1024

            return {
                "embedding": vector,
                "ram_used_mb": ram_used_mb
            }

        except Exception as e:
            import traceback
            print(traceback.format_exc())
            raise HTTPException(status_code=500, detail=str(e))

    return router