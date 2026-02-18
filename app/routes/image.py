from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import socket

from app.services.image_service import generate_image

router = APIRouter(
    prefix="/generate-image",
    tags=["Image Generation"]
)

class ImageRequest(BaseModel):
    prompt: str = Field(..., min_length=1)

@router.post("/")
def generate(request: ImageRequest):
    try:
        image_base64 = generate_image(request.prompt)

        return {
            "image_base64": image_base64,
            "container_id": socket.gethostname()
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
