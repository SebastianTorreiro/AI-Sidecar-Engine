from fastapi import APIRouter
from app.api.v1.endpoints import router as embed_router

# Main API router that aggregates all endpoints
api_router = APIRouter()

# Combine routers with specific prefixes
api_router.include_router(
    embed_router, 
    prefix="/v1", 
    tags=["embeddings"]
)
