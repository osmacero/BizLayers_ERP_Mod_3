from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Client(Base):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nit_o_rut: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
        index=True,
    )
    razon_social: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )
    pais: Mapped[str] = mapped_column(
        String(80),
        nullable=False,
    )