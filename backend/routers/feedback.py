"""
Rutas para recoger feedback de los usuarios sobre los minijuegos.

Permite que un usuario autenticado envíe valoraciones y comentarios
asociados a un juego concreto. El identificador del juego se pasa como
slug en el cuerpo de la petición.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import schemas
from ..deps import get_db, get_current_active_user
from ..models import Game, Feedback, User


router = APIRouter(prefix="", tags=["feedback"])


@router.post("/feedback")
def create_feedback(
    payload: schemas.FeedbackCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_active_user),
):
    """Crea una nueva entrada de feedback para el juego indicado.

    El slug del juego debe existir en la tabla ``games``. Si no existe,
    se devuelve un error 404. La valoración debe estar entre 1 y 5.
    """
    game = db.query(Game).filter(Game.slug == payload.game_slug).first()
    if not game:
        raise HTTPException(status_code=404, detail="Juego no encontrado")
    feedback = Feedback(
        user_id=user.id,
        game_id=game.id,
        rating=payload.rating,
        comment=payload.comment,
    )
    db.add(feedback)
    db.commit()
    return {"status": "ok"}