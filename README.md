# Api con Chatbots de Noticias con OpenRouter y FastAPI

Este proyecto implementa un **chatbot de noticias** utilizando **FastAPI** y la API de **OpenRouter** para LLMs. Permite interactuar con diferentes modelos de lenguaje (Mixtral y Gemini) y es fácilmente extensible para usar múltiples fuentes de noticias en tiempo casi real.

---

## 📦 Tecnologías utilizadas

- **Python 3.12+**
- **FastAPI** → Framework para crear APIs REST rápidas.
- **Requests** → Para llamar a la API de OpenRouter.
- **OpenRouter** → Para acceder a modelos LLM como Mixtral y Gemini.
- **dotenv** → Para manejar variables de entorno.
- **Uvicorn** → Servidor ASGI para correr la aplicación.
- **Logging** → Registro de actividad de la aplicación.

---

## 🔧 Instalación

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/tu-usuario/chatbot-noticias.git
   cd chatbot-noticias

2. Crear un archivo `.env` partiendo del archivo `.env_plantilla` con tus variables de entorno:
   ```env
   OPENROUTER_API_KEY=tu_api_key_aqui
   LLM_MODEL_MIXTRAL=mistralai/Mixtral-8x7B-Instruct
   LLM_MODEL_CHATGPT=openai/gpt-3.5-turbo
   PUERTO=8000

3. Levanta la API con docker:
   ```bash
   docker-compose up -d