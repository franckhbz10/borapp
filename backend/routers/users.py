"""
Rutas relacionadas con operaciones de usuarios en Borapp.

Incluye la obtención y modificación del propio perfil, así como
endpoints administrativos para listar, actualizar y eliminar usuarios.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import schemas
from ..models import User
from ..deps import get_db, get_current_active_user, get_current_active_admin


router = APIRouter(prefix="", tags=["users"])


@router.get("/me", response_model=schemas.UserRead)
def read_me(user: User = Depends(get_current_active_user)):
    return user


@router.put("/me", response_model=schemas.UserRead)
def update_me(
    payload: schemas.UserUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_active_user),
):
    if payload.email is not None:
        user.email = payload.email
    if payload.is_active is not None:
        user.is_active = payload.is_active
    if payload.is_admin is not None:
        user.is_admin = payload.is_admin
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.get("/admin/users", response_model=list[schemas.UserRead])
def admin_list_users(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_active_admin),
):
    return db.query(User).all()


@router.put("/admin/users/{user_id}", response_model=schemas.UserRead)
def admin_update_user(
    user_id: int,
    payload: schemas.UserUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_active_admin),
):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    if payload.email is not None:
        user.email = payload.email
    if payload.is_active is not None:
        user.is_active = payload.is_active
    if payload.is_admin is not None:
        user.is_admin = payload.is_admin
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.delete("/admin/users/{user_id}")
def admin_delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_active_admin),
):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    db.delete(user)
    db.commit()
    return {"status": "deleted"}