# Project State: Todo Verde AI Engine

**Current Status:** Bootstrapped & ML Engine Active.
**Target Role:** AI Sidecar for Semantic Search (RAG Pipeline).

## Tech Stack & Architecture
- **Framework:** FastAPI (Python 3.10+).
- **ML Engine:** `sentence-transformers` (`all-MiniLM-L6-v2`, 384 dimensions).
- **Database (Target):** Supabase (PostgreSQL with `pgvector`).
- **Pattern:** Clean Architecture (Routes -> Services -> Infrastructure).

## Active Components
- `app/services/ml_service.py`: Singleton `EmbeddingService` successfully loads the model into RAM on startup via FastAPI `lifespan`.
- `app/main.py`: Core entrypoint. `/health` returns `200 OK` with `model_loaded: true`.

## Engineering Standards & Best Practices (Strict Rules for AI Agent)
1. **Never Break the Singleton:** The ML model must only load ONCE. Do not instantiate the model inside route handlers.
2. **Type Safety & Validation:** Strict Pydantic schemas are mandatory for ALL incoming and outgoing data. No raw dictionaries in route responses. Use Python type hinting (`-> list[float]`, `text: str`) everywhere.
3. **Separation of Concerns:** - *Routers* only handle HTTP requests and responses.
   - *Services* handle business logic and ML inference.
   - *Infrastructure* handles external I/O (Database, external APIs).
4. **Concurrency Model:** Model inference (`.encode`) is CPU-bound and synchronous. Database calls and network requests must be `async`. Do NOT block the FastAPI Event Loop.
5. **Dependency Injection:** Use FastAPI's `Depends()` to inject services into routers. Do not use global variables for service instances outside of the lifespan context.
6. **Error Handling:** Catch specific exceptions at the Service layer and raise HTTPExceptions at the Router layer. No silent failures.