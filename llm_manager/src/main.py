# main.py
import logging
from fastapi import FastAPI
from services.openrouter_client import OpenRouterClient
from api.llm_api import create_llm_router
from dotenv import load_dotenv
import os
import sys

# Configurar logs
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s → %(message)s",
)

logger = logging.getLogger("main")

# Cargar variables de entorno
load_dotenv()

# Cargar y comprobar ApiKey
api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    logger.error("La variable de entorno OPENROUTER_API_KEY no está configurada.")
    sys.exit()
else:
    logger.info("API key cargada correctamente.")
    
# Cargar modelos
model_mixtral = os.getenv("LLM_MODEL_MIXTRAL")
model_gemini = os.getenv("LLM_MODEL_GEMINI")

if not model_mixtral or not model_gemini:
    logger.error("Debes definir LLM_MODEL_MIXTRAL y LLM_MODEL_GEMINI en tu .env.")
    sys.exit()
else:
    logger.info(f"Modelo Mixtral cargado: {model_mixtral}")
    logger.info(f"Modelo Gemini cargado: {model_gemini}")

# Crear cliente
client = OpenRouterClient(api_key)

# Crear app FastAPI
app = FastAPI(
    title="OpenRouter API con FastAPI",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

logger.info("Aplicación FastAPI inicializada.")

# Inyectar router
app.include_router(create_llm_router(client), prefix="/api", tags=["OpenRouter"])
logger.info("Router /api correctamente montado.")

if __name__ == "__main__":
    import uvicorn
    puerto = int(os.getenv("PUERTO"))
    logger.info(f"Iniciando servidor en puerto {puerto}...")
    uvicorn.run("main:app", host="0.0.0.0", port=puerto, reload=True)