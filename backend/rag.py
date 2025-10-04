"""
Funciones relacionadas con el sistema de recuperación y respuesta (RAG) de Borapp.

Este módulo se encarga de cargar el modelo de embeddings, generar vectores
para consultas y recuperar documentos relevantes almacenados en la base de
datos mediante la extensión pgvector. También gestiona el almacenamiento
de las consultas realizadas por los usuarios.
"""

from typing import List, Tuple

from sqlalchemy import text
from sqlalchemy.orm import Session
from sentence_transformers import SentenceTransformer

from .config import settings
from .models import RagDocument, RagQuery, Game, User


# Cargar el modelo de embeddings globalmente para reutilizar
model = SentenceTransformer(settings.embedding_model_id)


def embed_text(texto: str) -> List[float]:
    """Genera un vector de embedding normalizado para el texto dado."""
    embedding = model.encode(texto, normalize_embeddings=True)
    return embedding.tolist()


def retrieve_documents(
    db: Session, game_id: int, embedding: List[float], top_k: int
) -> List[Tuple[str, int]]:
    """Recupera los documentos más similares para un juego dado.

    Devuelve una lista de tuplas (documento, id) ordenadas por similitud
    descendente usando la distancia coseno.
    """
    embedding_str = "[" + ",".join(str(x) for x in embedding) + "]"
    # Usamos operador <=> de pgvector para distancia coseno (similaridad)
    query = text(
        """
        SELECT document, id
        FROM rag_documents
        WHERE game_id = :game_id
        ORDER BY embedding <=> :embedding
        LIMIT :top_k
        """
    )
    rows = db.execute(query, {"game_id": game_id, "embedding": embedding_str, "top_k": top_k}).fetchall()
    return [(row[0], row[1]) for row in rows]


def build_context(documents: List[str]) -> str:
    """Construye el contexto concatenando documentos con separadores."""
    parts = []
    for i, doc in enumerate(documents, 1):
        parts.append(f"===DOC {i}===\n{doc}")
    return "\n\n".join(parts)


def process_query(
    db: Session, user: User, game: Game, query_text: str, direction: str
) -> Tuple[str, str, List[str]]:
    """Procesa una consulta RAG: genera embedding, recupera documentos y construye respuesta.

    Devuelve una tupla (respuesta, contexto, fuentes). La respuesta es
    extractiva: devuelve el primer documento completo como respuesta breve.
    """
    embedding = embed_text(query_text)
    rows = retrieve_documents(db, game.id, embedding, settings.top_k)
    documents = [r[0] for r in rows]
    context = build_context(documents)
    answer = documents[0] if documents else ""
    sources = [str(r[1]) for r in rows]
    # Guardar en rag_queries
    rag_query = RagQuery(
        user_id=user.id if user else None,
        game_id=game.id,
        query=query_text,
        answer=answer,
        context=context,
    )
    db.add(rag_query)
    db.commit()
    return answer, context, sources