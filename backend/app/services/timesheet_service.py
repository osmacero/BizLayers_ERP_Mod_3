from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.timesheet import Timesheet
from app.schemas.timesheet import TimesheetCreate, TimesheetStatusUpdate


def get_timesheets(db: Session) -> list[Timesheet]:
    return list(
        db.scalars(
            select(Timesheet).order_by(Timesheet.id)
        )
    )


def get_timesheet_by_id(
    db: Session,
    timesheet_id: int,
) -> Timesheet | None:
    return db.get(Timesheet, timesheet_id)


def get_total_reported_hours(
    db: Session,
    assignment_id: int,
) -> int:
    total = db.scalar(
        select(
            func.coalesce(
                func.sum(Timesheet.horas_trabajadas),
                0,
            )
        ).where(
            Timesheet.asignacion_id == assignment_id
        )
    )

    return int(total)


def create_timesheet(
    db: Session,
    payload: TimesheetCreate,
) -> Timesheet:
    timesheet = Timesheet(
        asignacion_id=payload.asignacion_id,
        fecha_gasto=payload.fecha_gasto,
        horas_trabajadas=payload.horas_trabajadas,
        descripcion_tareas=payload.descripcion_tareas,
        estado_aprobacion=payload.estado_aprobacion,
    )

    db.add(timesheet)
    db.commit()
    db.refresh(timesheet)

    return timesheet


def update_timesheet_status(
    db: Session,
    timesheet: Timesheet,
    payload: TimesheetStatusUpdate,
) -> Timesheet:
    timesheet.estado_aprobacion = payload.estado_aprobacion

    db.commit()
    db.refresh(timesheet)

    return timesheet