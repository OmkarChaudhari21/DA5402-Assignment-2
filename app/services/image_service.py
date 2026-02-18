import requests
from app.config import HF_API_KEY

HF_MODEL_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-2"

def generate_image(prompt: str):
    headers = {
        "Authorization": f"Bearer {HF_API_KEY}"
    }

    payload = {
        "inputs": prompt
    }

    try:
        response = requests.post(HF_MODEL_URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()

        # HuggingFace returns image bytes
        image_bytes = response.content

        # Convert to base64 to return in JSON
        import base64
        image_base64 = base64.b64encode(image_bytes).decode("utf-8")

        return image_base64

    except requests.exceptions.RequestException as e:
        raise Exception(f"Image generation error: {str(e)}")
