from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.destination import Destination
from app.models.donation import Donation, DonationStatus
from app.models.institution import Institution


def list_destinations(db: Session):
    return (
        db.query(Destination)
        .order_by(Destination.created_at.desc())
        .all()
    )


def create_destination(db: Session, payload):
    donation = db.get(Donation, payload.donation_id)
    if not donation:
        raise ValueError("Doação não encontrada")

    institution = db.get(Institution, payload.institution_id)
    if not institution:
        raise ValueError("Instituição não encontrada")

    already_destined = (
        db.query(func.coalesce(func.sum(Destination.quantity_destined), 0.0))
        .filter(Destination.donation_id == donation.id)
        .scalar()
    )

    remaining_quantity = float(donation.quantity) - float(already_destined or 0.0)
    if payload.quantity_destined > remaining_quantity:
        raise ValueError("Quantidade destinada maior que a quantidade disponível")

    destination = Destination(**payload.model_dump())
    donation.institution_id = institution.id
    donation.status = DonationStatus.CONCLUIDA if payload.quantity_destined >= remaining_quantity else DonationStatus.DESTINADA

    db.add(destination)
    db.commit()
    db.refresh(destination)
    db.refresh(donation)
    return destination
