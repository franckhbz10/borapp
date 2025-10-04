"""
Definición de modelos de base de datos para Borapp usando SQLAlchemy ORM.

Incluye tablas para usuarios, sesiones, juegos, preguntas de juego,
ejecuciones de juegos, leaderboard diario, feedback, documentos y consultas
RAG. La extensión vector de pgvector se utiliza para almacenar embeddings.
"""

from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Text,
    DateTime,
    Date,
    ForeignKey,
    UniqueConstraint,
)
from sqlalchemy.orm import declarative_base, relationship
from pgvector.sqlalchemy import Vector

Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    is_admin = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    sessions = relationship("Session", back_populates="user", cascade="all, delete-orphan")
    runs = relationship("GameRun", back_populates="user", cascade="all, delete-orphan")
    feedbacks = relationship("Feedback", back_populates="user", cascade="all, delete-orphan")
    rag_queries = relationship("RagQuery", back_populates="user")


class Session(Base):
    __tablename__ = "sessions"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    token = Column(String(512), unique=True, nullable=False)
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="sessions")


class Game(Base):
    __tablename__ = "games"
    id = Column(Integer, primary_key=True)
    slug = Column(String(50), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    questions = relationship("GameQuestion", back_populates="game", cascade="all, delete-orphan")
    runs = relationship("GameRun", back_populates="game", cascade="all, delete-orphan")
    leaderboard_entries = relationship("LeaderboardDaily", back_populates="game", cascade="all, delete-orphan")
    feedbacks = relationship("Feedback", back_populates="game", cascade="all, delete-orphan")
    rag_documents = relationship("RagDocument", back_populates="game", cascade="all, delete-orphan")


class GameQuestion(Base):
    __tablename__ = "game_questions"
    id = Column(Integer, primary_key=True)
    game_id = Column(Integer, ForeignKey("games.id", ondelete="CASCADE"), nullable=False)
    question = Column(Text, nullable=False)
    answer = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    game = relationship("Game", back_populates="questions")


class GameRun(Base):
    __tablename__ = "game_runs"
    id = Column(Integer, primary_key=True)
    game_id = Column(Integer, ForeignKey("games.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    started_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    finished_at = Column(DateTime)
    score = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    game = relationship("Game", back_populates="runs")
    user = relationship("User", back_populates="runs")


class LeaderboardDaily(Base):
    __tablename__ = "leaderboard_daily"
    id = Column(Integer, primary_key=True)
    game_id = Column(Integer, ForeignKey("games.id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    score = Column(Integer, nullable=False)
    day = Column(Date, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    __table_args__ = (UniqueConstraint("game_id", "user_id", "day"),)

    game = relationship("Game", back_populates="leaderboard_entries")
    user = relationship("User")


class Feedback(Base):
    __tablename__ = "feedback"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    game_id = Column(Integer, ForeignKey("games.id", ondelete="CASCADE"), nullable=False)
    rating = Column(Integer)
    comment = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="feedbacks")
    game = relationship("Game", back_populates="feedbacks")


class RagDocument(Base):
    __tablename__ = "rag_documents"
    id = Column(Integer, primary_key=True)
    game_id = Column(Integer, ForeignKey("games.id", ondelete="CASCADE"), nullable=False)
    document = Column(Text, nullable=False)
    embedding = Column(Vector(384), nullable=False)

    game = relationship("Game", back_populates="rag_documents")


class RagQuery(Base):
    __tablename__ = "rag_queries"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"))
    game_id = Column(Integer, ForeignKey("games.id", ondelete="SET NULL"))
    query = Column(Text, nullable=False)
    answer = Column(Text)
    context = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    user = relationship("User", back_populates="rag_queries")
    game = relationship("Game")