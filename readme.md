# 🧠 AI-Sidecar Engine

> High-performance semantic search and Retrieval-Augmented Generation (RAG) microservice.

## 🏗️ Architecture Overview

The AI-Sidecar Engine is an isolated backend microservice designed to inject Artificial Intelligence capabilities—specifically dense vector embeddings and semantic search—into existing monolithic or serverless architectures. 

### Tech Stack
* **Core API:** Python 3, FastAPI (Asynchronous execution).
* **Vector Database:** Qdrant / pgvector (for high-dimensional similarity matching).
* **ORM & Persistence:** SQLAlchemy (Async).
* **Environment Management:** Uvicorn, Pydantic (Data validation).

## 🚀 Key Capabilities

* **Vector Embeddings Ingestion:** Transforms raw text/data into dense numerical vectors for latent space storage.
* **Semantic Matching Engine:** Executes high-speed nearest-neighbor searches (Cosine Similarity / Dot Product) to retrieve contextually relevant data.
* **RAG Pipeline Ready:** Acts as the critical retrieval backbone for passing verified context to Large Language Models (LLMs), effectively eliminating hallucinations.
* **Decoupled Architecture:** Built to run alongside primary application servers (like Next.js/Node) handling only the heavy ML mathematical workloads.

## 💻 Local Setup & Development

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/SebastianTorreiro/ai-sidecar-engine.git](https://github.com/SebastianTorreiro/ai-sidecar-engine.git)
   cd ai-sidecar-engine
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Create a `.env` file in the root directory mirroring the required variables for your Vector DB and Database instances.

5. **Initialize the server:**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```
   Access the interactive API documentation (Swagger UI) at: [http://localhost:8000/docs](http://localhost:8000/docs)
