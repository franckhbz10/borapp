"""
Esquemas de Pydantic para las peticiones y respuestas de la API de Borapp.

Define modelos de datos que se utilizan como serializadores y validador
de entrada/salida para los distintos endpoints.
"""

from datetime import datetime, date
from typing import Optional, List

from pydantic import BaseModel, EmailStr, Field


# -------------------------------
# Autenticación
# -------------------------------

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    sub: Optional[int] = None


class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserRead(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    is_admin: bool
    created_at: datetime

    class Config:
        orm_mode = True


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None
    is_admin: Optional[bool] = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# -------------------------------
# Juegos
# -------------------------------

class QuestionOut(BaseModel):
    id: int
    question: str

    class Config:
        orm_mode = True


class AnswerRequest(BaseModel):
    question_id: int
    answer: str


class AnswerResponse(BaseModel):
    correct: bool
    correct_answer: str
    score: int


class LeaderboardEntry(BaseModel):
    user_id: int
    email: str
    total_score: int


# -------------------------------
# Mentor RAG
# -------------------------------

class RagQueryRequest(BaseModel):
    query: str
    direction: str = Field(pattern="^(es→bora|bora→es)$")


class RagQueryResponse(BaseModel):
    answer: str
    context: str
    sources: List[str]


class RagHistoryEntry(BaseModel):
    id: int
    query: str
    answer: Optional[str]
    context: Optional[str]
    created_at: datetime


# -------------------------------
# Feedback
# -------------------------------

class FeedbackCreate(BaseModel):
    game_slug: str
    rating: int = Field(ge=1, le=5)
    comment: Optional[str] = None
