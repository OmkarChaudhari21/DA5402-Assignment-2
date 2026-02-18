import requests

LIBRE_TRANSLATE_URL = "https://libretranslate.com/translate"

def translate_text(text: str, target_language: str):
    payload = {
        "q": text,
        "source": "auto",
        "target": target_language,
        "format": "text"
    }

    try:
        response = requests.post(LIBRE_TRANSLATE_URL, data=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("translatedText")
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail="Translation service unavailable")
