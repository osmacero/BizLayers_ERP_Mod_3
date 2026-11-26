from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.auth import LoginRequest, TokenResponse
from app.services.auth_service import login_user

from app.core.dependencies import get_current_user, require_role
from app.models.user import User
from app.schemas.user import UserRead


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/login", response_model=TokenResponse)
def login(
    payload: LoginRequest,
    db: Session = Depends(get_db),
):
    result = login_user(db, payload)

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo electrónico o contraseña incorrectos",
        )

    return result

@router.get("/me", response_model=UserRead)
def get_me(
    current_user: User = Depends(get_current_user),
):
    return current_user

@router.get("/manager-only")
def manager_only(
    current_user: User = Depends(require_role("manager")),
):
    return {
        "message": "Acceso autorizado para manager",
        "user": current_user.email,
    }