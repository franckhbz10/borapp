"""
Configuración central para el backend de Borapp.

En lugar de depender de `pydantic` o `pydantic-settings`, este módulo
define una clase de configuración simple basada en variables de entorno.
Cada atributo de la clase ``Settings`` toma su valor de la
correspondiente variable de entorno o de un valor por defecto.

Se expone una instancia global ``settings`` que se cachea para que
otras partes de la aplicación puedan importarla sin volver a
evaluar las variables de entorno.
"""

import os
from functools import lru_cache
from dataclasses import dataclass


@dataclass
class Settings:
    """Clase de configuración simple.

    Cada atributo lee su valor de una variable de entorno si existe,
    de lo contrario utiliza un valor predeterminado. Las variables
    utilizadas se documentan junto a su atributo.
    """

    # Base de datos y conexiones
    db_url: str = os.environ.get(
        "DB_URL", "postgresql+psycopg://postgres:postgres@db:5432/borapp"
    )

    # Seguridad y autenticación
    jwt_secret: str = os.environ.get("JWT_SECRET", "dev_not_secret_change_me")
    jwt_algorithm: str = os.environ.get("JWT_ALGORITHM", "HS256")
    access_token_expire_minutes: int = int(
        os.environ.get("ACCESS_TOKEN_EXPIRE_MINUTES", "15")
    )
    refresh_token_expire_days: int = int(
        os.environ.get("REFRESH_TOKEN_EXPIRE_DAYS", "7")
    )

    # CORS y URLs
    cors_origins: str = os.environ.get("CORS_ORIGINS", "http://localhost:5173")
    frontend_url: str = os.environ.get("FRONTEND_URL", "http://localhost:5173")

    # Parámetros de embeddings
    embeddings_mode: str = os.environ.get("EMBEDDINGS_MODE", "local")
    embedding_model_id: str = os.environ.get(
        "EMBEDDING_MODEL_ID",
        "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
    )
    embedding_dim: int = int(os.environ.get("EMBEDDING_DIM", "384"))
    top_k: int = int(os.environ.get("TOP_K", "5"))

    # Desarrollo
    dev_inbox: bool = os.environ.get("DEV_INBOX", "false").lower() == "true"


@lru_cache()
def get_settings() -> Settings:
    """Devuelve una instancia cacheada de Settings."""
    return Settings()


settings: Settings = get_settings()