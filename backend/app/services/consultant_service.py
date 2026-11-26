
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.assignment import Assignment
from app.models.project import Project
from app.models.timesheet import Timesheet


def get_my_projects(db: Session, consultant_id: int) -> list[dict]:
    assignments = db.scalars(
        select(Assignment)
        .where(Assignment.consultor_id == consultant_id)
        .order_by(Assignment.id)
    ).all()

    results = []

    for assignment in assignments:
        project = db.get(Project, assignment.proyecto_id)

        timesheets = db.scalars(
            select(Timesheet)
            .where(Timesheet.asignacion_id == assignment.id)
            .order_by(Timesheet.fecha_gasto.desc())
        ).all()

        results.append({
            "asignacion_id": assignment.id,
            "proyecto_id": project.id,
            "nombre_proyecto": project.nombre_proyecto,
            "estado_proyecto": project.estado,
            "horas_asignadas": assignment.horas_asignadas,
            "horas_reportadas": sum(
                t.horas_trabajadas for t in timesheets
            ),
            "reportes": [
                {
                    "id": t.id,
                    "fecha_gasto": t.fecha_gasto.isoformat(),
                    "horas_trabajadas": t.horas_trabajadas,
                    "descripcion_tareas": t.descripcion_tareas,
                    "estado_aprobacion": t.estado_aprobacion,
                }
                for t in timesheets
            ],
        })

    return results
