"""
Middleware para registrar latencia y manejar errores inesperados.
"""

import time
import logging
from typing import Callable

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware


logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: Callable):
        start = time.perf_counter()
        try:
            response = await call_next(request)
            return response
        except Exception as exc:
            logger.exception("Unhandled error: %s", exc)
            raise
        finally:
            duration = (time.perf_counter() - start) * 1000
            logger.info("%s %s %.2fms", request.method, request.url.path, duration)