from decimal import Decimal

from sqlalchemy import select

from app.core.database import SessionLocal
from app.models.user import User
from app.schemas.user import UserCreate
from app.services.user_service import create_user


email = input("Email: ").strip()
nombre = input("Nombre completo: ").strip()
password = input("Password: ").strip()
tarifa = input("Tarifa por hora: ").strip()

with SessionLocal() as db:
    existing = db.scalar(
        select(User).where(User.email == email)
    )

    if existing is not None:
        raise SystemExit("Ya existe un usuario con ese correo.")

    payload = UserCreate(
        nombre=nombre,
        email=email,
        password=password,
        rol="consultor",
        tarifa_hora=Decimal(tarifa),
    )

    user = create_user(db, payload)

    print(f"CONSULTOR CREADO: {user.email} | ID: {user.id}")