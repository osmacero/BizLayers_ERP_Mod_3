from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user, require_role
from app.models.user import User
from app.schemas.assignment import AssignmentCreate, AssignmentRead
from app.services.assignment_service import (
    create_assignment,
    get_assignment_by_id,
    get_assignment_by_project_and_consultant,
    get_assignments,
)
from app.services.project_service import get_project_by_id


router = APIRouter(
    prefix="/assignments",
    tags=["Assignments"],
)


@router.get("", response_model=list[AssignmentRead])
def list_assignments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_assignments(db)


@router.get("/{assignment_id}", response_model=AssignmentRead)
def read_assignment(
    assignment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    assignment = get_assignment_by_id(db, assignment_id)

    if assignment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Asignación no encontrada",
        )

    return assignment


@router.post(
    "",
    response_model=AssignmentRead,
    status_code=status.HTTP_201_CREATED,
)
def register_assignment(
    payload: AssignmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("manager")),
):
    project = get_project_by_id(db, payload.proyecto_id)

    if project is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Proyecto no encontrado",
        )

    consultant = db.get(User, payload.consultor_id)

    if consultant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Consultor no encontrado",
        )

    if consultant.rol != "consultor":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El usuario seleccionado no tiene rol de consultor",
        )

    existing = get_assignment_by_project_and_consultant(
        db,
        payload.proyecto_id,
        payload.consultor_id,
    )

    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El consultor ya está asignado a este proyecto",
        )

    return create_assignment(db, payload)