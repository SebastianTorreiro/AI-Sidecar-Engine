from typing import List
from pydantic import BaseModel, ConfigDict, Field
from uuid import UUID

class EmbeddingRequest(BaseModel):
    # Pydantic V2 allows strict configurations, setting explicit limits and annotations
    text: str = Field(..., min_length=1, description="The input string to generate an embedding for")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "text": "This is a sample document to encode."
            }
        }
    )

class EmbeddingResponse(BaseModel):
    embedding: List[float] = Field(..., description="The generated 384-dimensional vector for the input text")
    dimensions: int = Field(default=384, description="The number of dimensions of the returned vector")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "embedding": [0.012, -0.054, 0.432],
                "dimensions": 384
            }
        }
    )

class VisitEmbeddingRequest(BaseModel):
    visit_id: str = Field(..., description="The UUID of the visit in Supabase")
    notes: str = Field(..., min_length=1, description="The visit notes to encode")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "visit_id": "123e4567-e89b-12d3-a456-426614174000",
                "notes": "Cliente solicitó poda de rosales y abono en área principal."
            }
        }
    )

class VisitEmbeddingResponse(BaseModel):
    success: bool = Field(..., description="Whether the operation succeeded")
    visit_id: str = Field(..., description="The UUID of the processed visit")
    message: str = Field(..., description="Detailed result message")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "success": True,
                "visit_id": "123e4567-e89b-12d3-a456-426614174000",
                "message": "Embedding updated successfully"
            }
        }
    )

class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1, description="The search query text")
    match_threshold: float = Field(default=0.7, description="Minimum similarity threshold (0 to 1)")
    match_count: int = Field(default=5, description="Maximum number of results to return")

class SearchResponseItem(BaseModel):
    visit_id: str = Field(..., description="The ID of the matching visit")
    notes: str = Field(..., description="The text notes from the matching visit")
    similarity: float = Field(..., description="Cosine similarity score (0 to 1)")

class SearchResponse(BaseModel):
    results: List[SearchResponseItem] = Field(..., description="List of matching visits ordered by similarity")
