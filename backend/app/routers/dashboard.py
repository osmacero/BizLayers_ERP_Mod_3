
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_role
from app.models.user import User
from app.schemas.dashboard import ManagerDashboard
from app.services.dashboard_service import get_manager_dashboard


router = APIRouter(
    prefix="/manager",
    tags=["Manager Dashboard"],
)


@router.get("/dashboard", response_model=ManagerDashboard)
def manager_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("manager")),
):
    return get_manager_dashboard(db)
