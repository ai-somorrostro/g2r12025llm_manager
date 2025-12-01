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