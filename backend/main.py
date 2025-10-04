"""
Punto de entrada para la aplicación FastAPI de Borapp.

Configura la aplicación, agrega middlewares de CORS y de logging,
e incluye todos los routers de la API. También expone un endpoint de
salud en ``/healthz`` para comprobar que el servicio está operativo.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

try:
    from .config import settings
    from .middlewares.logging_middleware import LoggingMiddleware
    from .routers import auth as auth_router
    from .routers import users as users_router
    from .routers import games as games_router
    from .routers import leaderboard as leaderboard_router
    from .routers import rag as rag_router
    from .routers import feedback as feedback_router
except ImportError:  # pragma: no cover - fallback cuando se ejecuta como script
    import os
    import sys

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if BASE_DIR not in sys.path:
        sys.path.append(BASE_DIR)

    from backend.config import settings  # type: ignore
    from backend.middlewares.logging_middleware import LoggingMiddleware  # type: ignore
    from backend.routers import auth as auth_router  # type: ignore
    from backend.routers import users as users_router  # type: ignore
    from backend.routers import games as games_router  # type: ignore
    from backend.routers import leaderboard as leaderboard_router  # type: ignore
    from backend.routers import rag as rag_router  # type: ignore
    from backend.routers import feedback as feedback_router  # type: ignore


def create_app() -> FastAPI:
    """Crea y configura la aplicación FastAPI para Borapp."""
    app = FastAPI(title="Borapp API (MVP)")

    # Configurar CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.cors_origins] if settings.cors_origins else ["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Middleware de logging para medir latencia y capturar errores
    app.add_middleware(LoggingMiddleware)

    # Incluir routers
    app.include_router(auth_router.router)
    app.include_router(users_router.router)
    app.include_router(games_router.router)
    app.include_router(leaderboard_router.router)
    app.include_router(rag_router.router)
    app.include_router(feedback_router.router)

    @app.get("/healthz")
    def healthz() -> dict[str, str]:
        """Endpoint de salud para comprobar que el servicio está operativo."""
        return {"status": "ok"}

    return app


# Instancia de aplicación para uvicorn
app = create_app()
