# Api con Chatbots de Noticias con OpenRouter y FastAPI

Este proyecto implementa una **API** utilizando **FastAPI** y la API de **OpenRouter** para LLMs, ademas de **Hugging Face** para los modelo de embedding. Permite interactuar con diferentes modelos de lenguaje y de embedding y es fácilmente extensible para usar múltiples fuentes de noticias en tiempo casi real.

---

## 📦 Tecnologías utilizadas

- **Python 3.12+**
- **FastAPI** → Framework para crear APIs REST rápidas.
- **Requests** → Para llamar a la API de OpenRouter.
- **OpenRouter** → Para acceder a los modelos.
- **dotenv** → Para manejar variables de entorno.
- **Uvicorn** → Servidor ASGI para correr la aplicación.
- **Logging** → Registro de actividad de la aplicación.

---

## 🔧 Instalación

1. Clonar el repositorio:
   ```bash
   git clone git@github.com:ai-somorrostro/g2r12025llm_manager.git
   cd g2r12025llm_manager/llm_manager

2. Crear un archivo `.env` partiendo del archivo `.env_plantilla` con tus variables de entorno:
   ```env
   OPENROUTER_API_KEY=tu_api_key_aqui
   LLM_MODEL_MIXTRAL=mistralai/Mixtral-8x7B-Instruct
   LLM_MODEL_GEMINI=google/gemini-2.5-flash-preview-09-2025
   LLM_MODEL_GPT35=openai/gpt-3.5-turbo
   LLM_MODEL_MISTRAL=mistralai/mistral-7b-instruct
   LLM_MODEL_LLAMA3=meta-llama/llama-3-8b-
   EMBEDDING_MODEL=all-mpnet-base-v2
   EMBEDDING_MODEL2=jhgan/ko-sroberta-multitask
   EMBEDDING_MODEL3=sentence-transformers/paraphrase-multilingual-mpnet-base-v2
   EMBEDDING_MODEL4=intfloat/multilingual-e5-base
   PUERTO=8000

3. Levanta la API con docker:
   ```bash
   docker-compose up -d