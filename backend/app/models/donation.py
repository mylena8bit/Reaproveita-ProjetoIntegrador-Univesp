from datetime import date, datetime
from enum import Enum

from sqlalchemy import CheckConstraint, Date, DateTime, Enum as SQLEnum, Float, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base, utcnow


class DonationStatus(str, Enum):
    DISPONIVEL = "DISPONIVEL"
    DESTINADA = "DESTINADA"
    CONCLUIDA = "CONCLUIDA"
    CANCELADA = "CANCELADA"


class Donation(Base):
    __tablename__ = "donations"
    __table_args__ = (
        CheckConstraint("quantity > 0", name="ck_donation_quantity_positive"),
        CheckConstraint("expiration_date >= CURRENT_DATE", name="ck_donation_expiration_date_valid"),
        Index("ix_donations_status", "status"),
        Index("ix_donations_location", "location"),
        Index("ix_donations_institution_id", "institution_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    category: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    quantity: Mapped[float] = mapped_column(Float, nullable=False)
    unit: Mapped[str] = mapped_column(String(50), nullable=False)
    expiration_date: Mapped[date] = mapped_column(Date, nullable=False)
    location: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[DonationStatus] = mapped_column(
        SQLEnum(DonationStatus, name="donation_status", native_enum=False),
        default=DonationStatus.DISPONIVEL,
        nullable=False,
    )
    institution_id: Mapped[int | None] = mapped_column(
        ForeignKey("institutions.id", ondelete="SET NULL"),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)

    institution = relationship("Institution", back_populates="donations")
    destinations = relationship("Destination", back_populates="donation", cascade="all, delete-orphan")
