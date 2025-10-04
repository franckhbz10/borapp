#!/usr/bin/env bash
set -euo pipefail

# Este script arranca el entorno de desarrollo para Borapp.
# Levanta los contenedores de base de datos y backend, aplica semillas de
# usuarios, ingesta el corpus RAG y, si existe la carpeta frontend,
# instala dependencias y arranca el servidor de desarrollo de Vite.

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"

cd "$ROOT_DIR"

echo "[dev] Levantando servicios con docker compose…"
docker compose -f infrastructure/docker-compose.yml up -d

echo "[dev] Esperando a que el backend esté listo…"
# Esperar hasta que el backend responda al healthcheck
until curl -s http://localhost:8000/healthz >/dev/null; do
  sleep 2
done

echo "[dev] Insertando usuarios de ejemplo…"
docker compose exec backend python ../scripts/seed_users.py

echo "[dev] Ingestando corpus RAG…"
docker compose exec backend python ../scripts/ingest.py

if [ -d frontend ]; then
  echo "[dev] Instalando dependencias del frontend…"
  (cd frontend && npm install)
  echo "[dev] Arrancando servidor de desarrollo del frontend…"
  (cd frontend && npm run dev -- --host 0.0.0.0 --port 5173 --strictPort)
else
  echo "[dev] Carpeta frontend/ no encontrada, omitido"
fi
