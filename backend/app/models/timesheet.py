from datetime import date

from sqlalchemy import CheckConstraint, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Timesheet(Base):
    __tablename__ = "reportes_horas"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    asignacion_id: Mapped[int] = mapped_column(
        ForeignKey("asignaciones.id"),
        nullable=False,
        index=True,
    )

    fecha_gasto: Mapped[date] = mapped_column(
        nullable=False,
    )

    horas_trabajadas: Mapped[int] = mapped_column(
        nullable=False,
    )

    descripcion_tareas: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    estado_aprobacion: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="Pendiente",
    )

    __table_args__ = (
        CheckConstraint(
            "horas_trabajadas > 0 AND horas_trabajadas <= 12",
            name="ck_reportes_horas_limite_diario",
        ),
        CheckConstraint(
            "estado_aprobacion IN ('Pendiente', 'Aprobado', 'Rechazado')",
            name="ck_reportes_horas_estado",
        ),
    )