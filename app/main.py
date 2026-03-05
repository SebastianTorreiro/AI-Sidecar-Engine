from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.services.ml_service import EmbeddingService
from app.api.router import api_router

# The service is a singleton, so we can instantiate it statically or during startup
embedding_service = EmbeddingService()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Load the machine learning model
    embedding_service.initialize()
    yield
    # Shutdown: Clean up the ML model
    embedding_service.shutdown()

app = FastAPI(
    title="AI Sidecar API",
    description="FastAPI service for executing local ML text embeddings",
    version="1.0.0",
    lifespan=lifespan
)

# Connect all routers to the app
app.include_router(api_router, prefix="/api")

@app.get("/health")
async def health_check():
    """Health check endpoint to verify server and model status."""
    return {
        "status": "ok",
        "model_loaded": embedding_service.is_loaded
    }
