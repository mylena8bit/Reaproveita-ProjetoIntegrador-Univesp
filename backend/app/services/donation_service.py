from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models.donation import Donation, DonationStatus
from app.models.destination import Destination
from app.models.institution import Institution


def list_donations(db: Session):
    query = (
        select(Donation)
        .options(joinedload(Donation.institution))
        .order_by(Donation.created_at.desc())
    )
    return db.execute(query).scalars().unique().all()


def get_donation(db: Session, donation_id: int) -> Donation:
    donation = db.get(Donation, donation_id)
    if not donation:
        raise ValueError("Doação não encontrada")
    return donation


def create_donation(db: Session, payload):
    donation = Donation(**payload.model_dump())
    db.add(donation)
    db.commit()
    db.refresh(donation)
    return donation


def update_donation(db: Session, donation_id: int, payload):
    donation = get_donation(db, donation_id)
    update_data = payload.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(donation, key, value)
    db.commit()
    db.refresh(donation)
    return donation


def delete_donation(db: Session, donation_id: int):
    donation = get_donation(db, donation_id)
    db.delete(donation)
    db.commit()


def count_total_donations(db: Session) -> int:
    return db.query(Donation).count()


def count_available_donations(db: Session) -> int:
    return db.query(Donation).filter(Donation.status == DonationStatus.DISPONIVEL).count()


def count_handled_donations(db: Session) -> int:
    return db.query(Donation).filter(Donation.status.in_([DonationStatus.DESTINADA, DonationStatus.CONCLUIDA])).count()


def list_available_donations(db: Session):
    query = (
        select(Donation)
        .options(joinedload(Donation.institution))
        .where(Donation.status == DonationStatus.DISPONIVEL)
        .order_by(Donation.created_at.desc())
    )
    return db.execute(query).scalars().unique().all()
