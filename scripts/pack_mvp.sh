#!/usr/bin/env bash
set -euo pipefail

# Nombre del archivo ZIP final
ZIP_NAME="borapp_mvp.zip"

# Directorios y patrones a excluir del empaquetado para mantener un ZIP ligero
EXCLUDES=(
  ".git/*"
  "node_modules/*"
  "venv/*"
  ".venv/*"
  "__pycache__/*"
  "*/__pycache__/*"
  ".pytest_cache/*"
  "dist/*"
  "build/*"
  ".DS_Store"
  "*.log"
  "$ZIP_NAME"
)

# Generar MANIFEST.txt si no existe
if [ ! -f MANIFEST.txt ]; then
  cat > MANIFEST.txt <<'EOF_MANIFEST'
.env.example
.gitignore
README.md
MANIFEST.txt
backend/__init__.py
backend/config.py
backend/deps.py
backend/auth.py
backend/rag.py
backend/models.py
backend/schemas.py
backend/middlewares/logging_middleware.py
backend/routers/__init__.py
backend/routers/auth.py
backend/routers/users.py
backend/routers/games.py
backend/routers/leaderboard.py
backend/routers/rag.py
backend/routers/feedback.py
backend/main.py
infrastructure/docker-compose.yml
sql/000_init_extension.sql
sql/001_init.sql
sql/002_seed.sql
scripts/seed_users.py
scripts/ingest.py
scripts/pack_mvp.sh
scripts/run_step2_dev.sh
scripts/smoke_step2.sh
data/.keep
frontend/package.json
frontend/vite.config.js
frontend/tailwind.config.js
frontend/postcss.config.js
frontend/index.html
frontend/src/index.css
frontend/src/main.js
frontend/src/routes.js
frontend/src/App.vue
frontend/src/components/Navbar.vue
frontend/src/components/Timer.vue
frontend/src/components/ScoreCard.vue
frontend/src/components/QuestionCard.vue
frontend/src/pages/Login.vue
frontend/src/pages/Register.vue
frontend/src/pages/Perfil.vue
frontend/src/pages/Leaderboard.vue
frontend/src/pages/Mentor.vue
frontend/src/pages/Feedback.vue
frontend/src/pages/AdminUsers.vue
EOF_MANIFEST
fi

echo "[pack] Creando $ZIP_NAME…"
EX_ARGS=()
for e in "${EXCLUDES[@]}"; do EX_ARGS+=(--exclude "$e"); done
# Crear el ZIP
zip -r "$ZIP_NAME" . "${EX_ARGS[@]}"
SIZE=$(du -h "$ZIP_NAME" | cut -f1)
echo "[pack] Listo: $ZIP_NAME ($SIZE)"