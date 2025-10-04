"""
Rutas para el mentor RAG de Borapp.

Permiten realizar consultas con recuperación de documentos por similitud de
coseno y mantener un historial de las consultas realizadas por cada usuario.

El endpoint de consulta determina automáticamente el minijuego en función
de la dirección de traducción: ``es→bora`` se corresponde con el juego
``mini1`` y ``bora→es`` con ``mini2``.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .. import schemas
from ..deps import get_db, get_current_active_user
from ..models import Game, RagQuery, User
from ..rag import process_query


router = APIRouter(prefix="", tags=["rag"])


def _slug_for_direction(direction: str) -> str:
    """Mapea una dirección de traducción al slug del minijuego."""
    if direction == "es→bora":
        return "mini1"
    elif direction == "bora→es":
        return "mini2"
    raise ValueError(f"Dirección no válida: {direction}")


@router.post("/rag/query", response_model=schemas.RagQueryResponse)
def rag_query(
    payload: schemas.RagQueryRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_active_user),
):
    """Procesa una consulta al mentor RAG y devuelve respuesta, contexto y fuentes.

    El slug del juego se determina en función de la dirección de traducción
    especificada en la petición. Si el juego no existe en la base de datos,
    se devuelve un error 404.
    """
    slug = _slug_for_direction(payload.direction)
    game = db.query(Game).filter(Game.slug == slug).first()
    if not game:
        raise HTTPException(status_code=404, detail="Juego no encontrado")
    answer, context, sources = process_query(db, user, game, payload.query, payload.direction)
    return schemas.RagQueryResponse(answer=answer, context=context, sources=sources)


@router.get("/rag/history", response_model=List[schemas.RagHistoryEntry])
def rag_history(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_active_user),
):
    """Devuelve el historial de consultas RAG realizadas por el usuario autenticado.

    Las consultas se ordenan de forma descendente por fecha de creación.
    """
    entries = (
        db.query(RagQuery)
        .filter(RagQuery.user_id == user.id)
        .order_by(RagQuery.created_at.desc())
        .all()
    )
    return [
        schemas.RagHistoryEntry(
            id=entry.id,
            query=entry.query,
            answer=entry.answer,
            context=entry.context,
            created_at=entry.created_at,
        )
        for entry in entries
    ]