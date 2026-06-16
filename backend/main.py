from fastapi import FastAPI
from backend.api.routes import router

app = FastAPI(title="RAG API")
app.include_router(router, prefix="/rag")