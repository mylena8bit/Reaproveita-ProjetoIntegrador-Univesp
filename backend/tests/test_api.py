import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
import app.database as database


@pytest.fixture()
def client():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    app.router.on_startup.clear()
    app.router.on_shutdown.clear()

    database.engine = engine
    database.SessionLocal = TestingSessionLocal
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_get_donation(client):
    payload = {
        "category": "Frutas",
        "description": "Bananas",
        "quantity": 10,
        "unit": "kg",
        "expiration_date": "2035-12-31",
        "location": "Mercado Central",
        "status": "DISPONIVEL",
    }

    create_response = client.post("/doacoes", json=payload)
    assert create_response.status_code == 201
    donation = create_response.json()
    assert donation["category"] == "Frutas"

    list_response = client.get("/doacoes")
    assert list_response.status_code == 200
    assert len(list_response.json()) >= 1

    get_response = client.get(f"/doacoes/{donation['id']}")
    assert get_response.status_code == 200
    assert get_response.json()["id"] == donation["id"]


def test_create_institution_and_metrics(client):
    institution_response = client.post(
        "/instituicoes",
        json={
            "name": "Fundação Vida",
            "description": "Instituição de apoio social",
            "address": "Rua A, 10",
            "phone": "11999999999",
            "email": "contato@fundacaovida.org",
        },
    )
    assert institution_response.status_code == 201

    metrics_response = client.get("/indicadores")
    assert metrics_response.status_code == 200
    assert "total_donations" in metrics_response.json()


def test_invalid_donation_rejected(client):
    response = client.post(
        "/doacoes",
        json={
            "category": "   ",
            "description": "Bananas",
            "quantity": 0,
            "unit": "kg",
            "expiration_date": "2020-01-01",
            "location": "Mercado Central",
            "status": "DISPONIVEL",
        },
    )
    assert response.status_code in {400, 422}
