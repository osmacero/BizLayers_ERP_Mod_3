from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.invoice import Invoice
from app.schemas.invoice import InvoiceCreate


def get_invoices(db: Session) -> list[Invoice]:
    return list(db.scalars(select(Invoice).order_by(Invoice.id)))


def get_invoice_by_id(db: Session, invoice_id: int) -> Invoice | None:
    return db.get(Invoice, invoice_id)


def create_invoice(db: Session, payload: InvoiceCreate) -> Invoice:
    invoice = Invoice(
        proyecto_id=payload.proyecto_id,
        numero_factura=payload.numero_factura,
        monto_facturado=payload.monto_facturado,
        fecha_emision=payload.fecha_emision,
        estado_pago=payload.estado_pago,
    )

    db.add(invoice)
    db.commit()
    db.refresh(invoice)

    return invoice