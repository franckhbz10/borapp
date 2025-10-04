"""
Modulo de autenticacion para Borapp.

Incluye utilidades para generar y verificar hashes de contrasena, asi como
para crear y decodificar tokens JWT de acceso y refresco.
"""

from datetime import datetime, timedelta
from typing import Any, Dict, Optional

import jwt
from passlib.context import CryptContext

from .config import settings


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def _build_token_payload(subject: int, expires_delta: timedelta, extra: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    payload: Dict[str, Any] = {"sub": str(subject), "exp": datetime.utcnow() + expires_delta}
    if extra:
        payload.update(extra)
    return payload


def create_access_token(subject: int) -> str:
    payload = _build_token_payload(subject, timedelta(minutes=settings.access_token_expire_minutes))
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def create_refresh_token(subject: int) -> str:
    payload = _build_token_payload(
        subject,
        timedelta(days=settings.refresh_token_expire_days),
        {"type": "refresh"},
    )
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> Dict[str, Any]:
    return jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
