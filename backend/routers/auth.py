"""
Rutas de autenticación para Borapp.

Incluye registro de usuarios, login, renovación de tokens y endpoints de
recuperación de contraseña (placeholders). También ofrece un endpoint de
bandeja de correo de desarrollo cuando ``DEV_INBOX`` está activado.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import schemas
from ..models import User
from ..deps import get_db
from ..auth import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
)
from ..config import settings


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=schemas.Token)
def register(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="El correo ya está registrado")
    user = User(email=payload.email, password_hash=hash_password(payload.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    access_token = create_access_token(user.id)
    refresh_token = create_refresh_token(user.id)
    return schemas.Token(access_token=access_token, refresh_token=refresh_token)


@router.post("/login", response_model=schemas.Token)
def login(payload: schemas.LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Credenciales incorrectas")
    access_token = create_access_token(user.id)
    refresh_token = create_refresh_token(user.id)
    return schemas.Token(access_token=access_token, refresh_token=refresh_token)


@router.post("/refresh", response_model=schemas.Token)
def refresh(token: str):
    # Este endpoint es un placeholder que simplemente devuelve error
    raise HTTPException(status_code=501, detail="No implementado")


@router.post("/forgot")
def forgot(email: schemas.EmailStr):
    # Stub para recuperación de contraseña
    raise HTTPException(status_code=501, detail="No implementado")


@router.post("/reset")
def reset(token: str, new_password: str):
    # Stub para restablecimiento de contraseña
    raise HTTPException(status_code=501, detail="No implementado")


@router.get("/dev-inbox")
def dev_inbox():
    if not settings.dev_inbox:
        raise HTTPException(status_code=404, detail="No disponible")
    return {"messages": []}