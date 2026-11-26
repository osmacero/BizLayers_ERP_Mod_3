from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.assignment import Assignment
from app.schemas.assignment import AssignmentCreate


def get_assignments(db: Session) -> list[Assignment]:
    return list(
        db.scalars(
            select(Assignment).order_by(Assignment.id)
        )
    )


def get_assignment_by_id(
    db: Session,
    assignment_id: int,
) -> Assignment | None:
    return db.get(Assignment, assignment_id)


def get_assignment_by_project_and_consultant(
    db: Session,
    project_id: int,
    consultant_id: int,
) -> Assignment | None:
    return db.scalar(
        select(Assignment).where(
            Assignment.proyecto_id == project_id,
            Assignment.consultor_id == consultant_id,
        )
    )


def create_assignment(
    db: Session,
    payload: AssignmentCreate,
) -> Assignment:
    assignment = Assignment(
        proyecto_id=payload.proyecto_id,
        consultor_id=payload.consultor_id,
        horas_asignadas=payload.horas_asignadas,
    )

    db.add(assignment)
    db.commit()
    db.refresh(assignment)

    return assignment

