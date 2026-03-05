# Current Task: Phase 3 - Semantic Search Engine (RAG Core)

**Target Files:**
- `app/schemas/embedding.py` (Update)
- `app/infrastructure/database.py` (Update)
- `app/api/v1/endpoints.py` (Update)

**Objective:** Implement the `/api/v1/similar-visits` endpoint to complete the RAG pipeline. The system must vectorize a search query and use Supabase RPC to find mathematically similar visit notes.

**Execution Requirements:**
1. **Schemas (`app/schemas/embedding.py`):**
   - Create `SearchRequest` (Fields: `query` (str), `match_threshold` (float, default 0.7), `match_count` (int, default 5)).
   - Create `SearchResponseItem` (Fields: `visit_id` (str), `notes` (str), `similarity` (float)).
   - Create `SearchResponse` (Fields: `results` (list[SearchResponseItem])).
2. **Infrastructure (`app/infrastructure/database.py`):**
   - Add method `search_similar_visits(query_embedding: list[float], match_threshold: float, match_count: int)` to `SupabaseClient`.
   - The method MUST call the Supabase RPC function: 
     `self.get_client().rpc('match_visit_notes', {'query_embedding': query_embedding, 'match_threshold': match_threshold, 'match_count': match_count}).execute()`
3. **Router (`app/api/v1/endpoints.py`):**
   - Create `POST /api/v1/similar-visits`.
   - Flow: Receive `SearchRequest` -> Vectorize `request.query` via `EmbeddingService` -> Pass the vector to `SupabaseClient.search_similar_visits` -> Return formatted `SearchResponse`.

**Constraints:**
- Apply your installed FastAPI/Python skills.
- Strictly separate concerns: Routers must not contain database logic.