"""
Dependencias comunes de FastAPI para manejar la base de datos y la autenticacion.

Proporciona funciones para obtener una sesion de base de datos y para
obtener al usuario actual autenticado y autorizado.
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from .config import settings
from .models import User
from .auth import decode_access_token


# Crear engine y session factory
engine = create_engine(settings.db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Session:
    """Proporciona una sesion de base de datos por solicitud."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def _unauthorized() -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciales no validas",
        headers={"WWW-Authenticate": "Bearer"},
    )


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    """Obtiene el usuario actual a partir de un token JWT."""
    try:
        payload = decode_access_token(token)
    except Exception:
        raise _unauthorized()

    user_id_raw = payload.get("sub")
    try:
        user_id = int(user_id_raw)
    except (TypeError, ValueError):
        raise _unauthorized()

    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user


def get_current_active_user(user: User = Depends(get_current_user)) -> User:
    """Verifica que el usuario este activo."""
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Usuario inactivo")
    return user


def get_current_active_admin(user: User = Depends(get_current_user)) -> User:
    """Verifica que el usuario tenga privilegios de administrador."""
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="No autorizado")
    return user
