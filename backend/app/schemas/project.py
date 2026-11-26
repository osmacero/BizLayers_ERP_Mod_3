from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


ProjectStatus = Literal["Planificación", "Activo", "Cerrado"]


class ProjectBase(BaseModel):
    cliente_id: int = Field(gt=0)
    nombre_proyecto: str = Field(min_length=2, max_length=150)
    presupuesto_total: Decimal = Field(ge=0)
    estado: ProjectStatus = "Planificación"


class ProjectCreate(ProjectBase):
    pass


class ProjectRead(ProjectBase):
    id: int

    model_config = ConfigDict(from_attributes=True)