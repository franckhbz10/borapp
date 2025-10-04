#!/usr/bin/env python
"""
Script de ingesta de documentos para el sistema RAG de Borapp.

Carga un corpus en formato JSON desde ``./data/dic_bora_castellano_rag2.json``,
genera embeddings usando un modelo de SentenceTransformer y los almacena
en la tabla ``rag_documents``. Si un minijuego tiene menos de 12
documentos, duplica entradas existentes hasta alcanzar ese mínimo.

Ejecutar dentro del contenedor del backend con:

```
docker compose exec backend python scripts/ingest.py
```
"""

import json
from pathlib import Path
from typing import List, Dict, Any

from sqlalchemy.orm import Session

from backend.models import Base, Game, RagDocument
from backend.deps import engine, SessionLocal
from backend.rag import embed_text


CORPUS_PATH = Path("data/dic_bora_castellano_rag2.json")


def load_corpus() -> List[Dict[str, Any]]:
    """Carga el corpus JSON si existe."""
    if not CORPUS_PATH.exists():
        print(f"[ingest] Archivo {CORPUS_PATH} no encontrado. Coloca el corpus y vuelve a intentar.")
        return []
    with CORPUS_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def ingest_documents(db: Session, corpus: List[Dict[str, Any]]) -> None:
    """Recorre el corpus e inserta documentos con sus embeddings."""
    for item in corpus:
        # Determinar slug del juego
        slug = item.get("game") or item.get("game_slug") or item.get("slug")
        if not slug:
            continue
        text = item.get("text") or item.get("question") or item.get("content")
        if not text:
            continue
        game = db.query(Game).filter(Game.slug == slug).first()
        if not game:
            # Ignorar documentos de juegos desconocidos
            continue
        embedding = embed_text(text)
        rd = RagDocument(game_id=game.id, document=text, embedding=embedding)
        db.add(rd)
    db.commit()


def top_up_documents(db: Session, minimum: int = 12) -> None:
    """Duplica documentos para cada juego hasta alcanzar un mínimo."""
    games = db.query(Game).all()
    for game in games:
        count = db.query(RagDocument).filter(RagDocument.game_id == game.id).count()
        if count == 0:
            continue
        if count < minimum:
            docs = (
                db.query(RagDocument)
                .filter(RagDocument.game_id == game.id)
                .all()
            )
            idx = 0
            while count < minimum:
                src = docs[idx % len(docs)]
                clone = RagDocument(
                    game_id=game.id,
                    document=src.document,
                    embedding=src.embedding,
                )
                db.add(clone)
                count += 1
                idx += 1
            db.commit()


def main() -> None:
    # Asegurarse de que las tablas existan
    Base.metadata.create_all(bind=engine)

    corpus = load_corpus()
    if not corpus:
        return
    db = SessionLocal()
    ingest_documents(db, corpus)
    top_up_documents(db)
    db.close()
    print("[ingest] Ingesta completada")


if __name__ == "__main__":
    main()