
from decimal import Decimal

from sqlalchemy import case, func, select
from sqlalchemy.orm import Session

from app.models.project import Project
from app.models.invoice import Invoice
from app.models.timesheet import Timesheet
from app.models.assignment import Assignment
from app.models.user import User


def get_manager_dashboard(db: Session) -> dict:
    """Calcula los indicadores financieros del ERP."""

    cero = Decimal("0.00")

    # 1. Presupuesto total de proyectos
    presupuesto_total = db.scalar(
        select(func.sum(Project.presupuesto_total))
    ) or cero

    # 2. Total facturado
    total_facturado = db.scalar(
        select(func.sum(Invoice.monto_facturado))
    ) or cero

    # 3. Total cobrado
    total_cobrado = db.scalar(
        select(
            func.sum(
                case(
                    (
                        Invoice.estado_pago == "Pagada",
                        Invoice.monto_facturado,
                    ),
                    else_=0,
                )
            )
        )
    ) or cero

    # 4. Costo de horas aprobadas
    total_gastado_nomina = db.scalar(
        select(
            func.sum(
                Timesheet.horas_trabajadas * User.tarifa_hora
            )
        )
        .join(
            Assignment,
            Timesheet.asignacion_id == Assignment.id,
        )
        .join(
            User,
            Assignment.consultor_id == User.id,
        )
        .where(Timesheet.estado_aprobacion == "Aprobado")
    ) or cero

    # 5. Porcentaje cobrado
    porcentaje_cobrado = (
        float((total_cobrado / total_facturado) * 100)
        if total_facturado > 0
        else 0.0
    )

    return {
        "presupuesto_total": presupuesto_total,
        "total_facturado": total_facturado,
        "total_gastado_nomina": total_gastado_nomina,
        "porcentaje_facturas_cobradas": porcentaje_cobrado,
    }
