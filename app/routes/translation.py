from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import socket

from app.services.translation_service import translate_text

router = APIRouter(
    prefix="/translate",
    tags=["Translation"]
)

class TranslationRequest(BaseModel):
    text: str = Field(..., min_length=1)
    target_language: str = Field(..., min_length=2)

@router.post("/")
def translate(request: TranslationRequest):
    try:
        translated = translate_text(request.text, request.target_language)

        return {
            "translated_text": translated,
            "container_id": socket.gethostname()
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
