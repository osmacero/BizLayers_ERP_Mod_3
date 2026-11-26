from sqlalchemy.orm import Session

from app.core.security import create_access_token
from app.schemas.auth import LoginRequest, TokenResponse
from app.services.user_service import authenticate_user


def login_user(
    db: Session,
    payload: LoginRequest,
) -> TokenResponse | None:

    user = authenticate_user(
        db,
        payload.email,
        payload.password,
    )

    if user is None:
        return None

    access_token = create_access_token(
        {
            "sub": str(user.id),
            "email": user.email,
            "role": user.rol,
        }
    )

    return TokenResponse(
        access_token=access_token,
        role=user.rol,
    )