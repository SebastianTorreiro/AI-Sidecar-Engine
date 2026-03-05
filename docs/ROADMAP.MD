# Todo Verde AI Engine - Roadmap

## Phase 1: Core Infrastructure & ML Singleton (Completed ✅)
- Bootstrap Python virtual environment and FastAPI foundation.
- Implement Singleton pattern to load the `all-MiniLM-L6-v2` model securely into memory.
- Validate service health via `/health` endpoint.

## Phase 1.5: Transport Layer & Validation (In Progress ⏳)
- Define strictly typed Pydantic Schemas for text input and vector output.
- Create POST `/api/v1/embed` endpoint to expose inference capabilities.
- Configure FastAPI routers and APIRouter modularity.

## Phase 2: Database Integration (Supabase pgvector)
- Install official Supabase Python client.
- Create the `DatabaseService` abstraction within the Infrastructure layer.
- Build POST `/api/v1/upsert-visit-embedding` (receives visit ID + notes, generates embedding, executes UPDATE on `notes_embedding` column).

## Phase 3: Semantic Search Engine (RAG Core)
- Build POST `/api/v1/similar-visits`.
- Process incoming search query into a 384-dimensional vector.
- Execute PostgreSQL RPC function to calculate Cosine Similarity via `pgvector`.
- Return top-k matches with structured payloads.

## Phase 4: Security & Deployment
- Implement API Key (Shared Secret) middleware to restrict access exclusively to the Next.js CRM backend.
- Write strict `Dockerfile` for deployment on VPS or Google Cloud Run.