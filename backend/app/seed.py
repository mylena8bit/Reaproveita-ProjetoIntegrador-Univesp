from datetime import date, timedelta

from sqlalchemy import func

from app.database import SessionLocal
from app.models.destination import Destination
from app.models.donation import Donation, DonationStatus
from app.models.institution import Institution


def seed_demo_data() -> None:
    db = SessionLocal()
    try:
        has_data = db.query(func.count(Donation.id)).scalar() > 0 or db.query(func.count(Institution.id)).scalar() > 0
        if has_data:
            return

        today = date.today()
        institution_one = Institution(
            name="Banco Solidário Central",
            description="Instituição de apoio a famílias em situação de vulnerabilidade.",
            address="Rua das Flores, 120 - Centro",
            phone="(11) 99999-0001",
            email="contato@bancosolidariocentral.org",
        )
        institution_two = Institution(
            name="Casa Esperança",
            description="Projeto comunitário com distribuição de alimentos e apoio social.",
            address="Av. das Palmeiras, 450 - Jardim Esperança",
            phone="(11) 99999-0002",
            email="contato@casaesperanca.org",
        )

        donation_one = Donation(
            category="Frutas",
            description="Bananas maduras prontas para consumo.",
            quantity=20,
            unit="kg",
            expiration_date=today + timedelta(days=45),
            location="Hortifruti Vila Nova",
            status=DonationStatus.DISPONIVEL,
        )
        donation_two = Donation(
            category="Pães",
            description="Pães integrais embalados, excedente do dia.",
            quantity=40,
            unit="un",
            expiration_date=today + timedelta(days=30),
            location="Padaria Boa Mesa",
            status=DonationStatus.DISPONIVEL,
        )
        donation_three = Donation(
            category="Legumes",
            description="Legumes frescos selecionados para doação.",
            quantity=18,
            unit="kg",
            expiration_date=today + timedelta(days=60),
            location="CEASA Regional",
            status=DonationStatus.DISPONIVEL,
        )

        db.add_all([institution_one, institution_two, donation_one, donation_two, donation_three])
        db.commit()

        destination = Destination(
            donation_id=donation_one.id,
            institution_id=institution_one.id,
            quantity_destined=12,
            destination_date=today + timedelta(days=12),
            observation="Entrega inicial para teste do fluxo operacional.",
        )
        db.add(destination)
        donation_one.institution_id = institution_one.id
        donation_one.status = DonationStatus.DESTINADA
        db.commit()
    finally:
        db.close()