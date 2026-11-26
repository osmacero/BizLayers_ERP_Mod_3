from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user, require_role
from app.models.user import User
from app.schemas.timesheet import (
    TimesheetCreate,
    TimesheetRead,
    TimesheetStatusUpdate,
)
from app.services.assignment_service import get_assignment_by_id
from app.services.timesheet_service import (
    create_timesheet,
    get_timesheet_by_id,
    get_timesheets,
    get_total_reported_hours,
    update_timesheet_status,
)


router = APIRouter(
    prefix="/timesheets",
    tags=["Timesheets"],
)


@router.get("", response_model=list[TimesheetRead])
def list_timesheets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_timesheets(db)


@router.get("/{timesheet_id}", response_model=TimesheetRead)
def read_timesheet(
    timesheet_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    timesheet = get_timesheet_by_id(db, timesheet_id)

    if timesheet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reporte de horas no encontrado",
        )

    return timesheet


@router.post(
    "",
    response_model=TimesheetRead,
    status_code=status.HTTP_201_CREATED,
)
def register_timesheet(
    payload: TimesheetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("consultor")),
):
    assignment = get_assignment_by_id(
        db,
        payload.asignacion_id,
    )

    if assignment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Asignación no encontrada",
        )

    if assignment.consultor_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No puedes reportar horas en una asignación de otro consultor",
        )

    reported_hours = get_total_reported_hours(
        db,
        payload.asignacion_id,
    )

    new_total = reported_hours + payload.horas_trabajadas

    if new_total > assignment.horas_asignadas:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Las horas reportadas superarían las "
                f"{assignment.horas_asignadas} horas asignadas"
            ),
        )

    return create_timesheet(db, payload)


@router.patch(
    "/{timesheet_id}/status",
    response_model=TimesheetRead,
)
def change_timesheet_status(
    timesheet_id: int,
    payload: TimesheetStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("manager")),
):
    timesheet = get_timesheet_by_id(db, timesheet_id)

    if timesheet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reporte de horas no encontrado",
        )

    return update_timesheet_status(
        db,
        timesheet,
        payload,
    )