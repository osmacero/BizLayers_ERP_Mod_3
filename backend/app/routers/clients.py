from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user, require_role
from app.models.user import User
from app.schemas.client import ClientCreate, ClientRead
from app.services.client_service import (
    create_client,
    get_client_by_id,
    get_client_by_tax_id,
    get_clients,
)


router = APIRouter(
    prefix="/clients",
    tags=["Clients"],
)


@router.get("", response_model=list[ClientRead])
def list_clients(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_clients(db)


@router.get("/{client_id}", response_model=ClientRead)
def read_client(
    client_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    client = get_client_by_id(db, client_id)

    if client is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Cliente no encontrado",
        )

    return client


@router.post(
    "",
    response_model=ClientRead,
    status_code=status.HTTP_201_CREATED,
)
def register_client(
    payload: ClientCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("manager")),
):
    existing = get_client_by_tax_id(db, payload.nit_o_rut)

    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ya existe un cliente con ese NIT o RUT",
        )

    return create_client(db, payload)