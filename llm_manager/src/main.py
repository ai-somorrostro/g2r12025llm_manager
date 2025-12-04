import logging
import os
import sys
import time
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from services.openrouter_client import OpenRouterClient
from api.llm_api import create_llm_router
from dotenv import load_dotenv

# ---------------------------
# Logging
# ---------------------------
log_formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s → %(message)s")
logger = logging.getLogger("main")
logger.setLevel(logging.INFO)
if not logger.handlers:
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(log_formatter)
    logger.addHandler(console_handler)

# ---------------------------
# Cargar .env
# ---------------------------
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")
puerto = int(os.getenv("PUERTO", 8000))

if not api_key:
    logger.error("OPENROUTER_API_KEY no configurada.")
    sys.exit()

# ---------------------------
# Verificar modelos
# ---------------------------
model_mixtral = os.getenv("LLM_MODEL_MIXTRAL")
model_gemini = os.getenv("LLM_MODEL_GEMINI")
model_gpt35 = os.getenv("LLM_MODEL_GPT35")
model_mistral = os.getenv("LLM_MODEL_MISTRAL")
model_llama3 = os.getenv("LLM_MODEL_LLAMA3")
model_embedding = os.getenv("EMBEDDING_MODEL")

if not all([model_mixtral, model_gemini, model_gpt35, model_mistral, model_llama3, model_embedding]):
    logger.error(
        "Debes definir todos los modelos en tu .env: Mixtral, Gemini, GPT-3.5, Mistral, LLaMA-3, Embedding."
    )
    sys.exit()

# ---------------------------
# Cliente OpenRouter
# ---------------------------
client = OpenRouterClient(api_key)

# ---------------------------
# FastAPI
# ---------------------------
app = FastAPI(
    title="OpenRouter API",
    version="1.4.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# ---------------------------
# Middleware para medir tiempo de respuesta
# ---------------------------
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(round(process_time, 4))
    return response

# ---------------------------
# Manejo global de excepciones
# ---------------------------
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"detail": str(exc)})

# ---------------------------
# Montar router con todos los endpoints, incluyendo /embed
# ---------------------------
app.include_router(create_llm_router(client), prefix="/api", tags=["OpenRouter"])

# ---------------------------
# Ejecutar servidor
# ---------------------------
if __name__ == "__main__":
    import uvicorn
    logger.info("API key cargada correctamente.")
    logger.info(f"Modelo Mixtral: {model_mixtral}")
    logger.info(f"Modelo Gemini: {model_gemini}")
    logger.info(f"Modelo GPT-3.5: {model_gpt35}")
    logger.info(f"Modelo Mistral: {model_mistral}")
    logger.info(f"Modelo LLaMA-3: {model_llama3}")
    logger.info(f"Modelo Embedding: {model_embedding}")
    uvicorn.run("main:app", host="0.0.0.0", port=puerto, reload=True, log_level="info")