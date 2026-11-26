from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


UserRole = Literal["manager", "consultor"]


class UserBase(BaseModel):
    nombre: str = Field(min_length=2, max_length=120)
    email: EmailStr
    rol: UserRole
    tarifa_hora: Decimal = Field(ge=0)


class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)


class UserRead(UserBase):
    id: int
    fecha_registro: datetime

    model_config = ConfigDict(from_attributes=True)