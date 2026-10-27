from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.destination import Destination
from app.models.donation import Donation, DonationStatus
from app.models.institution import Institution


def get_dashboard_metrics(db: Session) -> dict[str, float | int]:
    total_donations = db.query(Donation).count()
    available_donations = db.query(Donation).filter(Donation.status == DonationStatus.DISPONIVEL).count()
    handled_donations = db.query(Donation).filter(Donation.status.in_([DonationStatus.DESTINADA, DonationStatus.CONCLUIDA])).count()
    total_institutions = db.query(Institution).count()
    total_food_quantity_donated = db.query(func.coalesce(func.sum(Destination.quantity_destined), 0.0)).scalar() or 0.0

    return {
        "total_donations": total_donations,
        "available_donations": available_donations,
        "handled_donations": handled_donations,
        "total_institutions": total_institutions,
        "total_food_quantity_donated": float(total_food_quantity_donated),
    }
