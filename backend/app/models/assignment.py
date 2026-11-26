from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Assignment(Base):
    __tablename__ = "asignaciones"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    proyecto_id: Mapped[int] = mapped_column(
        ForeignKey("proyectos.id"),
        nullable=False,
        index=True,
    )

    consultor_id: Mapped[int] = mapped_column(
        ForeignKey("usuarios.id"),
        nullable=False,
        index=True,
    )

    horas_asignadas: Mapped[int] = mapped_column(
        nullable=False,
    )

    __table_args__ = (
        CheckConstraint(
            "horas_asignadas > 0",
            name="ck_asignaciones_horas_asignadas",
        ),
        UniqueConstraint(
            "proyecto_id",
            "consultor_id",
            name="uq_asignaciones_proyecto_consultor",
        ),
    )