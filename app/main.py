from fastapi import FastAPI
from app.routes import translation, image

app = FastAPI(
    title="Multi-Modal AI API",
    description="Translation and Image Generation Service",
    version="1.0.0"
)

# Register routers
app.include_router(translation.router)
app.include_router(image.router)

@app.get("/")
def root():
    return {"message": "Multi-Modal API is running"}
