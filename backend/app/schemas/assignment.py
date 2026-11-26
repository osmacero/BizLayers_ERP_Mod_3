from pydantic import BaseModel, ConfigDict, Field


class AssignmentBase(BaseModel):
    proyecto_id: int = Field(gt=0)
    consultor_id: int = Field(gt=0)
    horas_asignadas: int = Field(gt=0)


class AssignmentCreate(AssignmentBase):
    pass


class AssignmentRead(AssignmentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)