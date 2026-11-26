from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.client import Client
from app.schemas.client import ClientCreate


def get_clients(db: Session) -> list[Client]:
    return list(
        db.scalars(
            select(Client).order_by(Client.id)
        )
    )


def get_client_by_id(
    db: Session,
    client_id: int,
) -> Client | None:
    return db.get(Client, client_id)


def get_client_by_tax_id(
    db: Session,
    nit_o_rut: str,
) -> Client | None:
    return db.scalar(
        select(Client).where(Client.nit_o_rut == nit_o_rut)
    )


def create_client(
    db: Session,
    payload: ClientCreate,
) -> Client:

    client = Client(
        nit_o_rut=payload.nit_o_rut,
        razon_social=payload.razon_social,
        pais=payload.pais,
    )

    db.add(client)
    db.commit()
    db.refresh(client)

    return client