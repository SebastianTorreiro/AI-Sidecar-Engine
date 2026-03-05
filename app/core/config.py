from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    SUPABASE_URL: str
    SUPABASE_SERVICE_KEY: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

# type: ignore le dice a Pyright: "Yo sé lo que hago, Pydantic inyectará esto en Runtime"
settings = Settings()  # type: ignore

# AGREGAR ESTAS DOS LÍNEAS TEMPORALMENTE:
print("\n" + "="*50)
print(f"SUERO DE LA VERDAD - LLAVE CARGADA: {settings.SUPABASE_SERVICE_KEY[:35]}...")
print("="*50 + "\n")