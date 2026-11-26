from pydantic import BaseModel, ConfigDict, Field


class ClientBase(BaseModel):
    nit_o_rut: str = Field(min_length=3, max_length=50)
    razon_social: str = Field(min_length=2, max_length=150)
    pais: str = Field(min_length=2, max_length=80)


class ClientCreate(ClientBase):
    pass


class ClientRead(ClientBase):
    id: int

    model_config = ConfigDict(from_attributes=True)