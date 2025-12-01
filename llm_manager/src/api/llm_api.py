from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import logging

logger = logging.getLogger("llm_api")

class LLMRequest(BaseModel):
    prompt: str