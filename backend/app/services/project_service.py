from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.project import Project
from app.schemas.project import ProjectCreate


def get_projects(db: Session) -> list[Project]:
    return list(db.scalars(select(Project).order_by(Project.id)))


def get_project_by_id(db: Session, project_id: int) -> Project | None:
    return db.get(Project, project_id)


def create_project(db: Session, payload: ProjectCreate) -> Project:
    project = Project(
        cliente_id=payload.cliente_id,
        nombre_proyecto=payload.nombre_proyecto,
        presupuesto_total=payload.presupuesto_total,
        estado=payload.estado,
    )

    db.add(project)
    db.commit()
    db.refresh(project)

    return project