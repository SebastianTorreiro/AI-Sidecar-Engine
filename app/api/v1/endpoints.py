from fastapi import APIRouter, Depends, HTTPException
from typing import Annotated

from app.schemas.embedding import (
    EmbeddingRequest, EmbeddingResponse, 
    VisitEmbeddingRequest, VisitEmbeddingResponse,
    SearchRequest, SearchResponse, SearchResponseItem
)
from app.services.ml_service import EmbeddingService
from app.infrastructure.database import SupabaseClient

# Create v1 endpoints router
router = APIRouter()

# Dependency injection for the EmbeddingService singleton
def get_embedding_service() -> EmbeddingService:
    service = EmbeddingService()
    if not service.is_loaded:
        raise HTTPException(status_code=503, detail="Embedding service is not available or model is still loading")
    return service

@router.post("/embed", response_model=EmbeddingResponse, summary="Generate Vector Embedding")
async def generate_embedding(
    request: EmbeddingRequest,
    ml_service: Annotated[EmbeddingService, Depends(get_embedding_service)]
) -> EmbeddingResponse:
    """
    Generate a vector embedding for a given text string using the pre-loaded ML model.
    """
    try:
        # Generate embedding safely utilizing the dedicated service
        embedding_vector = await ml_service.generate_embedding(request.text)
        
        return EmbeddingResponse(
            embedding=embedding_vector,
            dimensions=len(embedding_vector)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/upsert-visit-embedding", response_model=VisitEmbeddingResponse, summary="Upsert Visit Notes Embedding")
async def upsert_visit_embedding(
    request: VisitEmbeddingRequest,
    ml_service: Annotated[EmbeddingService, Depends(get_embedding_service)]
) -> VisitEmbeddingResponse:
    """
    Generate an embedding for the provided visit notes and immediately store it in the Supabase database.
    """
    try:
        # 1. Generate the embedding from the visit notes
        embedding_vector = await ml_service.generate_embedding(request.notes)
        
        # 2. Get the operational DB client
        supabase = SupabaseClient.get_client()
        
        # 3. Execute the UPDATE statement securely
        result = supabase.table("visits").update({
            "notes_embedding": embedding_vector
        }).eq("id", request.visit_id).execute()
        
        if hasattr(result, 'data') and len(result.data) == 0:
             raise HTTPException(status_code=404, detail="Visit ID not found, update failed")

        return VisitEmbeddingResponse(
            success=True,
            visit_id=request.visit_id,
            message="Embedding successfully generated and stored in Supabase."
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Operation failed: {str(e)}")

@router.post("/similar-visits", response_model=SearchResponse, summary="Search similar visits")
async def search_similar_visits(
    request: SearchRequest,
    ml_service: Annotated[EmbeddingService, Depends(get_embedding_service)]
) -> SearchResponse:
    """
    Search for similar visits using semantic vector search via pgvector.
    """
    try:
        # 1. Vectorize the search query
        query_embedding = await ml_service.generate_embedding(request.query)
        
        # 2. Query the database using Supabase RPC
        result = SupabaseClient.search_similar_visits(
            query_embedding=query_embedding,
            match_threshold=request.match_threshold,
            match_count=request.match_count
        )
        
        # 3. Format response
        items = []
        if hasattr(result, 'data') and isinstance(result.data, list):
            for row in result.data:
                if isinstance(row, dict):
                    sim_val = row.get('similarity', 0.0)
                    sim = float(sim_val) if isinstance(sim_val, (int, float, str)) else 0.0
                    items.append(SearchResponseItem(
                        visit_id=str(row.get('id', row.get('visit_id', ''))),
                        notes=str(row.get('notes', '')),
                        similarity=sim
                    ))
            
        return SearchResponse(results=items)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")
