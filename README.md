# Borapp MVP

Esta versión del repositorio amplía el scaffolding inicial e implementa un
MVP funcional de **Borapp**. Incluye un backend con endpoints de
autenticación, juegos, leaderboard, mentor RAG y administración, así como un
frontend basado en Vue 3 que consume esos endpoints. Todo el RAG se
realiza localmente con embeddings Multilingual MiniLM (384 dimensiones) y
similaridad coseno.

## Contenido del repositorio

| Ruta | Descripción breve |
| --- | --- |
| `.env.example` | Archivo de ejemplo con variables de entorno necesarias para ejecutar la aplicación. |
| `infrastructure/docker-compose.yml` | Compose que define los servicios de base de datos PostgreSQL con pgvector y el servicio de backend basado en Python. |
| `backend/` | Código base del API utilizando FastAPI y la lista de dependencias en `requirements.txt`. |
| `sql/` | Scripts SQL para crear extensiones, tablas e insertar seeds de preguntas. |
| `scripts/` | Scripts de utilidades para sembrar usuarios, realizar la ingesta de documentos RAG y arrancar el entorno de desarrollo (`run_step2_dev.sh`, `smoke_step2.sh`, `pack_mvp.sh`). |
| `data/` | Directorio donde debe colocarse el corpus JSON (`dic_bora_castellano_rag2.json`). |
| `frontend/` | Cliente web desarrollado con Vue 3, Pinia, Vue Router y Tailwind CSS. El código está organizado en componentes `.vue` y gestionado mediante Vite. |

## Requisitos previos

- Tener instalado Docker y Docker Compose.
- Para ejecutar el frontend fuera de contenedores se requiere Node 22 LTS.

## Configuración y puesta en marcha

1. **Copiar variables de entorno**

   Copia el archivo `.env.example` como `.env` y ajusta las variables según tus
   necesidades (por ejemplo, credenciales de la base de datos o orígenes CORS permitidos).

2. **Levantar los servicios y el frontend**

   Desde la raíz del proyecto ejecuta el script de desarrollo que se encarga de
   arrancar Docker Compose, sembrar usuarios, ingestar documentos y arrancar el frontend:

   ```bash
   bash scripts/run_step2_dev.sh
   ```

   El script levanta los contenedores de base de datos y backend, ejecuta las
   semillas de usuarios (`scripts/seed_users.py`), procesa el corpus de RAG
   (`scripts/ingest.py`) y, si existe la carpeta `frontend/`, instala las
   dependencias de NPM e inicia el servidor de desarrollo de Vite que sirve la
   interfaz en `http://localhost:5173`.

3. **Comprobar la salud del backend**

   Una vez que el contenedor `borapp-backend` esté ejecutándose, puedes verificar que la API responde accediendo a:

   ```bash
   curl http://localhost:8000/healthz
   ```

   Deberías obtener como respuesta:

   ```json
   {"status": "ok"}
   ```

## Seeding de usuarios

Para crear usuarios de prueba con contraseñas encriptadas, ejecuta el script dentro del contenedor de backend:

```bash
docker compose exec backend python scripts/seed_users.py
```

Esto insertará usuarios de ejemplo definidos en `scripts/seed_users.py`. Si un correo ya existe, no se volverá a insertar.

## Ingesta de documentos RAG

1. Coloca tu corpus JSON en la ruta `./data/dic_bora_castellano_rag2.json`. El archivo debe ser una lista de objetos con al menos un campo de texto (`question`, `text` o `content`) y un identificador de juego (`game` o `game_slug`).

2. Ejecuta el script de ingesta dentro del contenedor de backend:

```bash
docker compose exec backend python scripts/ingest.py
```

Este script cargará el corpus, generará embeddings utilizando el modelo
`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` en CPU y guardará
los resultados en la tabla `rag_documents`. Si un minijuego tiene menos de 12
documentos, duplicará entradas hasta alcanzar ese mínimo.

## Notas adicionales

- **RAG sin LLM**: Este MVP se centra en la estructura de almacenamiento y en la
  generación de embeddings. No se incluyen llamadas a modelos de lenguaje en
  producción.
- **Implementación de endpoints**: Esta versión incluye implementaciones mínimas
  para autenticación, perfil de usuario, minijuegos (preguntas y respuestas),
  leaderboard, mentor RAG, historial de consultas, feedback y administración
  de usuarios. Estas funcionalidades pueden ampliarse en iteraciones futuras.
- **Frontend responsivo**: El frontend se ha implementado con Vue 3 y sus
  dependencias gestionadas mediante NPM. Los componentes de navegación,
  temporizador, tarjetas de puntuación y de pregunta están escritos en
  archivos `.vue` y compilados por Vite. Se usa Tailwind CSS con enfoque
  mobile‑first. Para poner en marcha la interfaz necesitas Node 22 LTS. El
  script `run_step2_dev.sh` ejecuta `npm install` y `npm run dev` dentro de
  `frontend/` automáticamente.
- **Empaquetado ligero**: Utiliza `scripts/pack_mvp.sh` para crear el archivo
  `borapp_mvp.zip` con la estructura del proyecto excluyendo directorios de
  dependencias (`node_modules`, entornos virtuales, caches, `dist`, `build`, etc.).
- **Pruebas rápidas**: Ejecuta `bash scripts/smoke_step2.sh` para realizar una
  batería de pruebas básicas que registran un usuario, inician sesión, piden
  una pregunta, envían una respuesta, consultan el mentor RAG, recuperan el
  leaderboard y comprueban la salud de la API.