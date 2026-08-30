import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.translation import router as translation_router
from app.config.settings import settings

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title="Translator + Corrector",
    description="Educational chatbot with LangGraph agent orchestration",
    version="1.0.0",
)

# CORS allows the Next.js frontend (localhost:3000) to call this API during development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(translation_router)


@app.get("/health")
def health():
    return {"status": "ok"}
