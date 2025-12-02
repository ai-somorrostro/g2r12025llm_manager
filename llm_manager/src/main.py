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

# --------------------------
# Configuración de logging
# --------------------------
log_formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s → %(message)s")
logger = logging.getLogger("main")
logger.setLevel(logging.INFO)

# Evitar que se agreguen handlers duplicados si se recarga
if not logger.handlers:
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(log_formatter)
    logger.addHandler(console_handler)

# --------------------------
# Cargar variables de entorno
# --------------------------
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")
puerto = int(os.getenv("PUERTO", 8000))

if not api_key:
    logger.error("La variable de entorno OPENROUTER_API_KEY no está configurada.")
    sys.exit()

# Verificar modelos
model_mixtral = os.getenv("LLM_MODEL_MIXTRAL")
model_gemini = os.getenv("LLM_MODEL_GEMINI")

if not model_mixtral or not model_gemini:
    logger.error("Debes definir LLM_MODEL_MIXTRAL y LLM_MODEL_GEMINI en tu .env.")
    sys.exit()

# --------------------------
# Crear cliente OpenRouter
# --------------------------
client = OpenRouterClient(api_key)

# --------------------------
# Crear app FastAPI
# --------------------------
app = FastAPI(
    title="OpenRouter API con FastAPI",
    version="1.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# --------------------------
# Middleware para medir tiempo de requests
# --------------------------
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(round(process_time, 4))
    logger.info(f"[Request] {request.method} {request.url.path} → {process_time:.2f}s")
    return response

# --------------------------
# Manejo global de excepciones
# --------------------------
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"[Excepción] {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc)},
    )

# --------------------------
# Montar router de LLM
# --------------------------
app.include_router(create_llm_router(client), prefix="/api", tags=["OpenRouter"])

# --------------------------
# Ejecutar servidor con uvicorn
# --------------------------
if __name__ == "__main__":
    import uvicorn
    logger.info("API key cargada correctamente.")
    logger.info(f"Modelo Mixtral: {model_mixtral}")
    logger.info(f"Modelo Gemini: {model_gemini}")
    logger.info("Aplicación FastAPI inicializada.")
    logger.info("Router /api montado correctamente.")
    logger.info(f"Iniciando servidor en http://0.0.0.0:{puerto}")
    uvicorn.run("main:app", host="0.0.0.0", port=puerto, reload=True, log_level="info")
