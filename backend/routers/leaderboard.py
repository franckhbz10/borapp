"""
Rutas para consultar el leaderboard en Borapp.

Por ahora se expone un único endpoint que devuelve el top 10 de usuarios
por puntuación total acumulada en todos los juegos.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from ..deps import get_db
from ..models import LeaderboardDaily, User
from .. import schemas


router = APIRouter(prefix="/leaderboard", tags=["leaderboard"])


@router.get("/top10", response_model=list[schemas.LeaderboardEntry])
def top10(db: Session = Depends(get_db)):
    # Calcular suma de puntuaciones por usuario
    results = (
        db.query(
            LeaderboardDaily.user_id,
            User.email,
            func.sum(LeaderboardDaily.score).label("total_score"),
        )
        .join(User, LeaderboardDaily.user_id == User.id)
        .group_by(LeaderboardDaily.user_id, User.email)
        .order_by(func.sum(LeaderboardDaily.score).desc())
        .limit(10)
        .all()
    )
    return [
        schemas.LeaderboardEntry(user_id=row[0], email=row[1], total_score=row[2])
        for row in results
    ]