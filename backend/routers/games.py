"""
Rutas para gestionar las preguntas y respuestas de los minijuegos.

Se proporcionan endpoints para obtener una pregunta aleatoria de cada
minijuego y para enviar respuestas. Las puntuaciones se registran en
``game_runs`` y ``leaderboard_daily``.
"""

from datetime import date, datetime
import random

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import schemas
from ..deps import get_db, get_current_active_user
from ..models import Game, GameQuestion, GameRun, LeaderboardDaily, User


router = APIRouter(prefix="/games", tags=["games"])


def _get_game(db: Session, slug: str) -> Game:
    game = db.query(Game).filter(Game.slug == slug).first()
    if not game:
        raise HTTPException(status_code=404, detail="Juego no encontrado")
    return game


@router.get("/mini1/question", response_model=schemas.QuestionOut)
def get_mini1_question(db: Session = Depends(get_db)):
    game = _get_game(db, "mini1")
    questions = db.query(GameQuestion).filter(GameQuestion.game_id == game.id).all()
    if not questions:
        raise HTTPException(status_code=404, detail="No hay preguntas disponibles")
    question = random.choice(questions)
    return question  # type: ignore


@router.post("/mini1/answer", response_model=schemas.AnswerResponse)
def answer_mini1(
    payload: schemas.AnswerRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_active_user),
):
    game = _get_game(db, "mini1")
    question = db.get(GameQuestion, payload.question_id)
    if not question or question.game_id != game.id:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada")
    is_correct = question.answer.strip().lower() == payload.answer.strip().lower()
    score = 1 if is_correct else 0
    run = GameRun(
        game_id=game.id,
        user_id=user.id,
        started_at=datetime.utcnow(),
        finished_at=datetime.utcnow(),
        score=score,
    )
    db.add(run)
    today = date.today()
    entry = (
        db.query(LeaderboardDaily)
        .filter(
            LeaderboardDaily.game_id == game.id,
            LeaderboardDaily.user_id == user.id,
            LeaderboardDaily.day == today,
        )
        .first()
    )
    if entry:
        entry.score += score
    else:
        entry = LeaderboardDaily(game_id=game.id, user_id=user.id, score=score, day=today)
        db.add(entry)
    db.commit()
    return schemas.AnswerResponse(correct=is_correct, correct_answer=question.answer, score=score)


@router.get("/mini2/question", response_model=schemas.QuestionOut)
def get_mini2_question(db: Session = Depends(get_db)):
    game = _get_game(db, "mini2")
    questions = db.query(GameQuestion).filter(GameQuestion.game_id == game.id).all()
    if not questions:
        raise HTTPException(status_code=404, detail="No hay preguntas disponibles")
    question = random.choice(questions)
    return question  # type: ignore


@router.post("/mini2/answer", response_model=schemas.AnswerResponse)
def answer_mini2(
    payload: schemas.AnswerRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_active_user),
):
    game = _get_game(db, "mini2")
    question = db.get(GameQuestion, payload.question_id)
    if not question or question.game_id != game.id:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada")
    is_correct = question.answer.strip().lower() == payload.answer.strip().lower()
    score = 1 if is_correct else 0
    run = GameRun(
        game_id=game.id,
        user_id=user.id,
        started_at=datetime.utcnow(),
        finished_at=datetime.utcnow(),
        score=score,
    )
    db.add(run)
    today = date.today()
    entry = (
        db.query(LeaderboardDaily)
        .filter(
            LeaderboardDaily.game_id == game.id,
            LeaderboardDaily.user_id == user.id,
            LeaderboardDaily.day == today,
        )
        .first()
    )
    if entry:
        entry.score += score
    else:
        entry = LeaderboardDaily(game_id=game.id, user_id=user.id, score=score, day=today)
        db.add(entry)
    db.commit()
    return schemas.AnswerResponse(correct=is_correct, correct_answer=question.answer, score=score)