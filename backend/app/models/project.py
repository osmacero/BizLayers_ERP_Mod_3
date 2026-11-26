from decimal import Decimal

from sqlalchemy import CheckConstraint, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Project(Base):
    __tablename__ = "proyectos"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    cliente_id: Mapped[int] = mapped_column(
        ForeignKey("clientes.id"),
        nullable=False,
        index=True,
    )

    nombre_proyecto: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    presupuesto_total: Mapped[Decimal] = mapped_column(
        Numeric(14, 2),
        nullable=False,
    )

    estado: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="Planificación",
    )

    __table_args__ = (
        CheckConstraint(
            "presupuesto_total >= 0",
            name="ck_proyectos_presupuesto_total",
        ),
        CheckConstraint(
            "estado IN ('Planificación', 'Activo', 'Cerrado')",
            name="ck_proyectos_estado",
        ),
    )