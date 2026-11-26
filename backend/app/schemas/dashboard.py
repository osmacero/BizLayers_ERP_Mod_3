
from decimal import Decimal

from pydantic import BaseModel, Field


class ManagerDashboard(BaseModel):
    presupuesto_total: Decimal = Field(
        ge=0,
        description="Presupuesto acumulado de los proyectos"
    )

    total_facturado: Decimal = Field(
        ge=0,
        description="Valor total de las facturas emitidas"
    )

    total_gastado_nomina: Decimal = Field(
        ge=0,
        description="Costo de las horas aprobadas"
    )

    porcentaje_facturas_cobradas: float = Field(
        ge=0,
        le=100,
        description="Porcentaje del monto facturado que ha sido cobrado"
    )
