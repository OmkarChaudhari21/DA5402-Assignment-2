import os
from dotenv import load_dotenv

load_dotenv()

TRANSLATION_API_KEY = os.getenv("TRANSLATION_API_KEY")
IMAGE_API_KEY = os.getenv("IMAGE_API_KEY")

HF_API_KEY = os.getenv("HF_API_KEY")

if not HF_API_KEY:
    raise ValueError("HF_API_KEY not set")

