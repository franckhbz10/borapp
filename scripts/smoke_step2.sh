#!/usr/bin/env bash
set -euo pipefail

# Pruebas rápidas para verificar que la API de Borapp funciona correctamente.
# Realiza las siguientes acciones:
#   1. Registra un nuevo usuario aleatorio.
#   2. Solicita una pregunta del minijuego 1 y responde con texto dummy.
#   3. Realiza una consulta RAG.
#   4. Consulta el leaderboard y la salud del servicio.

API_BASE="http://localhost:8000"
EMAIL="smoke_$(date +%s)@example.com"
PASSWORD="password"

echo "[smoke] Registrando usuario: $EMAIL"
TOKEN_JSON=$(curl -s -X POST "$API_BASE/auth/register" \
  -H 'Content-Type: application/json' \
  -d "{\"email\":\"$EMAIL\",\"password\":\"$PASSWORD\"}")

ACCESS=$(python -c "import sys, json; print(json.load(sys.stdin)['access_token'])" <<< "$TOKEN_JSON")
echo "[smoke] Token de acceso obtenido"

echo "[smoke] Obteniendo pregunta de mini1…"
QUESTION_JSON=$(curl -s "$API_BASE/games/mini1/question")
QUESTION_ID=$(python -c "import sys, json; print(json.load(sys.stdin)['id'])" <<< "$QUESTION_JSON")
QUESTION_TEXT=$(python -c "import sys, json; print(json.load(sys.stdin)['question'])" <<< "$QUESTION_JSON")
echo "[smoke] Pregunta: $QUESTION_TEXT (ID $QUESTION_ID)"

echo "[smoke] Enviando respuesta…"
ANSWER_JSON=$(curl -s -X POST "$API_BASE/games/mini1/answer" \
  -H "Authorization: Bearer $ACCESS" \
  -H 'Content-Type: application/json' \
  -d "{\"question_id\":$QUESTION_ID,\"answer\":\"respuesta\"}")
echo "[smoke] Respuesta: $ANSWER_JSON"

echo "[smoke] Realizando consulta RAG…"
RAG_JSON=$(curl -s -X POST "$API_BASE/rag/query" \
  -H "Authorization: Bearer $ACCESS" \
  -H 'Content-Type: application/json' \
  -d '{"query":"hola","direction":"es→bora"}')
echo "[smoke] RAG: $RAG_JSON"

echo "[smoke] Consultando leaderboard…"
LEADERBOARD=$(curl -s "$API_BASE/leaderboard/top10")
echo "[smoke] Leaderboard: $LEADERBOARD"

echo "[smoke] Verificando salud…"
HEALTH=$(curl -s "$API_BASE/healthz")
echo "[smoke] Health: $HEALTH"

echo "[smoke] Pruebas completadas"