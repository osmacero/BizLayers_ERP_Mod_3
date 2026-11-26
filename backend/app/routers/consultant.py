
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_role
from app.models.user import User
from app.services.consultant_service import get_my_projects


router = APIRouter(
    prefix="/consultor",
    tags=["Consultant Dashboard"],
)


@router.get("/mis-proyectos")
def consultant_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("consultor")),
):
    return get_my_projects(db, current_user.id)
