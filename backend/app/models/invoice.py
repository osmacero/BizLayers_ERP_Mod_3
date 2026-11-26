from datetime import date
from decimal import Decimal

from sqlalchemy import CheckConstraint, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Invoice(Base):
    __tablename__ = "facturas"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    proyecto_id: Mapped[int] = mapped_column(
        ForeignKey("proyectos.id"),
        nullable=False,
        index=True,
    )

    numero_factura: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
        index=True,
    )

    monto_facturado: Mapped[Decimal] = mapped_column(
        Numeric(14, 2),
        nullable=False,
    )

    fecha_emision: Mapped[date] = mapped_column(
        nullable=False,
        default=date.today,
    )

    estado_pago: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="Pendiente",
    )

    __table_args__ = (
        CheckConstraint(
            "monto_facturado > 0",
            name="ck_facturas_monto_facturado",
        ),
        CheckConstraint(
            "estado_pago IN ('Pendiente', 'Pagada')",
            name="ck_facturas_estado_pago",
        ),
    )