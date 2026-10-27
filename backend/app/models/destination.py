from datetime import date, datetime

from sqlalchemy import CheckConstraint, Date, DateTime, Float, ForeignKey, Index, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base, utcnow


class Destination(Base):
    __tablename__ = "destinations"
    __table_args__ = (
        CheckConstraint("quantity_destined > 0", name="ck_destination_quantity_positive"),
        Index("ix_destinations_donation_id", "donation_id"),
        Index("ix_destinations_institution_id", "institution_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    donation_id: Mapped[int] = mapped_column(ForeignKey("donations.id", ondelete="CASCADE"), nullable=False)
    institution_id: Mapped[int] = mapped_column(ForeignKey("institutions.id", ondelete="CASCADE"), nullable=False)
    quantity_destined: Mapped[float] = mapped_column(Float, nullable=False)
    destination_date: Mapped[date] = mapped_column(Date, nullable=False)
    observation: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)

    donation = relationship("Donation", back_populates="destinations")
    institution = relationship("Institution", back_populates="destinations")
