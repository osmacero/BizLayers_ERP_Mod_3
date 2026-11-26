from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


TimesheetStatus = Literal["Pendiente", "Aprobado", "Rechazado"]


class TimesheetBase(BaseModel):
    asignacion_id: int = Field(gt=0)
    fecha_gasto: date
    horas_trabajadas: int = Field(gt=0, le=12)
    descripcion_tareas: str = Field(min_length=3)
    estado_aprobacion: TimesheetStatus = "Pendiente"


class TimesheetCreate(TimesheetBase):
    pass


class TimesheetRead(TimesheetBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

class TimesheetStatusUpdate(BaseModel):
    estado_aprobacion: TimesheetStatus