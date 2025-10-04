#!/usr/bin/env python
"""
Script para sembrar usuarios iniciales en la base de datos de Borapp.

Crea usuarios de ejemplo con contraseñas encriptadas utilizando bcrypt. El
script puede ejecutarse de manera idempotente: si un correo ya existe, no
se inserta de nuevo. Para utilizarlo, ejecuta dentro del contenedor del
backend:

```
docker compose exec backend python scripts/seed_users.py
```
"""

from backend.models import Base, User
from backend.auth import hash_password
from backend.deps import engine, SessionLocal


def main() -> None:
    # Asegurarse de que las tablas existan
    Base.metadata.create_all(bind=engine)

    users_to_create = [
        {"email": "admin@example.com", "password": "admin", "is_admin": True},
        {"email": "user1@example.com", "password": "password", "is_admin": False},
        {"email": "user2@example.com", "password": "password", "is_admin": False},
    ]

    db = SessionLocal()
    for u in users_to_create:
        existing = db.query(User).filter(User.email == u["email"]).first()
        if existing:
            continue
        user = User(
            email=u["email"],
            password_hash=hash_password(u["password"]),
            is_active=True,
            is_admin=u.get("is_admin", False),
        )
        db.add(user)
    db.commit()
    db.close()


if __name__ == "__main__":
    main()