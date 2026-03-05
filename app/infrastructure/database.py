from supabase import create_client, Client
from app.core.config import settings

class SupabaseClient:
    """
    Singleton-like wrapper for the Supabase client.
    Initializes using the Service Role Key to bypass RLS for internal microservice mutations.
    """
    _client: Client | None = None

    @classmethod
    def get_client(cls) -> Client:
        if cls._client is None:
            url = settings.SUPABASE_URL
            # CRITICAL: We use the service key, not the anon key, for admin privileges
            key = settings.SUPABASE_SERVICE_KEY
            
            cls._client = create_client(url, key)
            
        return cls._client

    @classmethod
    def search_similar_visits(cls, query_embedding: list[float], match_threshold: float, match_count: int):
        client = cls.get_client()
        result = client.rpc(
            'match_visit_notes', 
            {
                'query_embedding': query_embedding, 
                'match_threshold': match_threshold, 
                'match_count': match_count
            }
        ).execute()
        return result
