"""Paquete de routers para Borapp.

Este módulo reexporta todos los routers disponibles para que puedan
importarse fácilmente desde ``backend.main``. Cada submódulo define
las rutas correspondientes a un ámbito concreto (autenticación, juegos,
leaderboard, RAG, feedback, etc.).
"""

from . import auth  # noqa: F401
from . import users  # noqa: F401
from . import games  # noqa: F401
from . import leaderboard  # noqa: F401
from . import rag  # noqa: F401
from . import feedback  # noqa: F401