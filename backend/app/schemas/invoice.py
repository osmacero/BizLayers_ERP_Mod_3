from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


InvoiceStatus = Literal["Pendiente", "Pagada"]


class InvoiceBase(BaseModel):
    proyecto_id: int = Field(gt=0)
    numero_factura: str = Field(min_length=1, max_length=50)
    monto_facturado: Decimal = Field(gt=0)
    fecha_emision: date
    estado_pago: InvoiceStatus = "Pendiente"


class InvoiceCreate(InvoiceBase):
    pass


class InvoiceRead(InvoiceBase):
    id: int

    model_config = ConfigDict(from_attributes=True)