import asyncio
import logging
from typing import List, Optional
from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)

class EmbeddingService:
    _instance: Optional['EmbeddingService'] = None
    _model: Optional[SentenceTransformer] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(EmbeddingService, cls).__new__(cls)
        return cls._instance
    
    def initialize(self, model_name: str = "all-MiniLM-L6-v2"):
        """Loads the model into memory. Loads only once for the Singleton instance."""
        if self._model is None:
            logger.info(f"Loading embedding model: {model_name}")
            self._model = SentenceTransformer(model_name)
            logger.info("Embedding model loaded successfully.")

    def shutdown(self):
        """Cleans up the model to free memory."""
        if self._model is not None:
            logger.info("Shutting down embedding model...")
            self._model = None
            logger.info("Embedding model shut down.")

    @property
    def is_loaded(self) -> bool:
        return self._model is not None

    async def generate_embedding(self, text: str) -> List[float]:
        """
        Generates an embedding for the given text without blocking the event loop.
        """
        if self._model is None:
            raise RuntimeError("Embedding model is not loaded. Call initialize() first.")
        
        # Run the synchronous .encode() in a separate thread to prevent blocking the event loop
        # .tolist() converts the numpy array to a python list of floats
        loop = asyncio.get_running_loop()
        embedding = await loop.run_in_executor(
            None, 
            lambda: self._model.encode(text).tolist()
        )
        return embedding
